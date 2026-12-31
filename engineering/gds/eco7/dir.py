"""Rebuild the directory ECOs from the frozen tileq RTL and preserve the reference."""
import json,subprocess as sp,shutil,difflib,hashlib,concurrent.futures as cf
from pathlib import Path as P
base=P('stage/new')
def change(t,pre):
    a=t.index('    // Decode the grant alongside')
    b=t.index('    // ------------------------------------------------------------ what the others see',a)
    prefix="""
    // Direct one-hot selection follows exactly the round-robin cursor of hbf_rr.
    // Separate prefix decisions avoid the round trip through a binary encoder.
    function automatic logic [NP-1:0] pick_first(input logic [NP-1:0] r);
        logic [NP-1:0] low;
        low[0] = r[0];
        for (int i=1; i<NP; i++) low[i] = r[i] && !|(r & ((NP'(1) << i)-1'b1));
        return low;
    endfunction
"""
    for op in ['ck','sn','xf']:
        prefix+="""
    logic [NP-1:0] @after;
    wire [NP-1:0] @masked = @after & @_rq;
    wire [NP-1:0] @pick = (|@masked) ? pick_first(@masked) : pick_first(@_rq);
    always_ff @(posedge clk or negedge rst_n)
        if (!rst_n) @after <= '0;
        else if (@_ld) for (int j=0; j<NP; j++) @after[j] <= j > int'(@_p);
""".replace('@',op).replace('always_ff '+op+'(','always_ff @(')
    logic="""
    // A valid offer owns a resident plane entry. Copy its payload at the same
    // edge as the tag. A stalled consumer freezes both tag and payload.
    wire [NB-1:0] choose_ck, choose_sn, choose_xf;
    for (genvar i=0; i<NB; i++) begin : offer
        localparam int P = i / 2;
        assign choose_ck[i] = (ck_p == lp_t'(P)) && ck_e[P] == 1'(i);
        assign choose_sn[i] = (sn_p == lp_t'(P)) && sn_e[P] == 1'(i);
        assign choose_xf[i] = xq_v ? xq_b == b_t'(i) :
                            ((xf_p == lp_t'(P)) && xf_e[P] == 1'(i));
    end
    for (genvar i=0; i<ROW_W+3; i++) begin : capture
        wire [NB-1:0] bits;
        for (genvar j=0; j<NB; j++) begin : src
            if (i<ROW_W) assign bits[j] = row[j][i];
            else assign bits[j] = lvl[j][i-ROW_W];
        end
        if (i<ROW_W) begin : address
            always_ff @(posedge clk)
                if (!rst_n) {ck_row[i],sn_row[i],xf_row[i]} <= '0;
                else begin
                    if (ck_ld) ck_row[i] <= |(bits & choose_ck);
                    if (sn_ld) sn_row[i] <= |(bits & choose_sn);
                    if (xf_free) xf_row[i] <= |(bits & choose_xf);
                end
        end else begin : level
            always_ff @(posedge clk)
                if (!rst_n) {sn_lvl[i-ROW_W], xf_lvl[i-ROW_W]} <= '0;
                else begin
                    if (sn_ld) sn_lvl[i-ROW_W] <= |(bits & choose_sn);
                    if (xf_free) xf_lvl[i-ROW_W] <= |(bits & choose_xf);
                end
        end
    end

"""
    if pre:
        for op in ['ck','sn','xf']:
            logic=logic.replace('('+op+"_p == lp_t'(P))",op+'pick[P]')
        logic=prefix.replace("&&!|","&& ~|").replace("&& !|","&& ~|")+logic
    t=t[:a]+logic+t[b:]
    for op in ['ck','sn','xf']:
        t=t.replace(f'$onehot({op}_sel) && {op}_sel[{op}_b] && ', '')
    t=t.replace('so row and stage need no copy.', 'so the captured row and stage stay valid.')
    return t
def run(name):
    p=base/'tileq'
    d=base/name
    d.mkdir(exist_ok=True)
    shutil.copytree(p/'src',d/'src',dirs_exist_ok=True)
    f=d/'src/hbf_rd_dir.sv'
    old=f.read_text()
    f.write_text(change(old,name in ('pickq','pick0')))
    (d/'candidate.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),f.read_text().splitlines(True),'a/'+f.name,'b/'+f.name)))
    script=(p/'synth.ys').read_text()
    if name.endswith('0'):script=script.replace('NP_Q=1 -G LAT_Q=1','NP_Q=0 -G LAT_Q=0')
    (d/'synth.ys').write_text(script)
    if not (d/'lib').exists():(d/'lib').symlink_to('../../flow/lib')
    (d/'rtl.json').write_text(json.dumps({k:hashlib.sha256((d/'src'/P(k).name).read_bytes()).hexdigest() for k in json.loads((p/'rtl.json').read_text())},indent=2)+'\n')
    z=P('s8')/name
    z.mkdir(exist_ok=True)
    ref=P('s5/duoq')
    shutil.copytree(ref/'fpga',z/'fpga',dirs_exist_ok=True)
    shutil.copytree(d/'src',z/'stages'/name,dirs_exist_ok=True)
    if name.endswith('0'):
        for file in (z/'fpga').glob('*.sv'):
            if file.name in ('probe.sv','compare_tb.sv'):
                file.write_text(file.read_text().replace('.NP_Q(1)', '.NP_Q(0)').replace('.LAT_Q(1)', '.LAT_Q(0)'))
    for script in ('verilate.sh','run_xsim.sh','impl.sh'):
        (z/script).write_text((ref/script).read_text().replace('duoq',name).replace('-j 4','-j 2'))
    def local():
        with (z/'local.log').open('w') as log:
            rc=sp.call(['bash','verilate.sh'],cwd=z,stdout=log,stderr=sp.STDOUT)
        (z/'local.rc').write_text(str(rc)+'\n')
        if not rc:(z/'verilator.log').write_bytes(b''.join((z/f'verilator/v{i}.log').read_bytes() for i in range(8)))
        print(name,'RTL',rc,flush=True)
    with cf.ThreadPoolExecutor(1) as pool:
        sim=pool.submit(local)
        with (d/'synth.log').open('w') as log:
            rc=sp.call(['yosys','-Q','-m',str(P.home()/'.local/src/yosys-slang/build/slang.so'),'-s','synth.ys'],cwd=d,stdout=log,stderr=sp.STDOUT)
        (d/'synth.rc').write_text(str(rc)+'\n')
        print(name,'synth',rc,flush=True)
        sim.result()
if __name__=='__main__':
    import sys
    with cf.ThreadPoolExecutor(3) as pool:list(pool.map(run,sys.argv[1:] or ['capq','pickq','pick0']))

"""Build new, isolated inputs from the P0 ECOs. No interface changes."""
import json,hashlib,shutil,subprocess as sp,concurrent.futures as cf,difflib,re
from pathlib import Path
src=Path('stage/new')
base=Path('s5')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hbf(t,wide):
    # Keep the original tag and request protocol. Compute two separate local row products.
    a=t.index('    logic [NB-1:0] ck_sel')
    b=t.index('    for (genvar i = 0; i < ROW_W+3;',a)
    orig=t[a:b]
    split=orig.replace('ck_sel, sn_sel, xf_sel;','ck_sel, sn_sel;').replace('{ck_sel[b], sn_sel[b], xf_sel[b]}','{ck_sel[b], sn_sel[b]}')
    split=split[:split.index('            if (xf_free)')] + """            end
        end
    end
    // The FIFO and bypass tags are compared in parallel. Both registers freeze on a stalled offer.
    (* keep *) logic [NP-1:0] xf_first, xf_second;
    wire [NB-1:0] xf_sel;
    for (genvar p = 0; p < NP; p++) begin : local_transfer
        wire from_fifo = xq_v && xq_b[LP_LG:1] == lp_t'(p);
        wire bypass = !xq_v && xf_p == lp_t'(p);
        always_ff @(posedge clk) begin
            if (!rst_n) begin
                xf_first[p] <= 1'b0;
                xf_second[p] <= 1'b0;
            end else if (xf_free) begin
                xf_first[p] <= (from_fifo && !xq_b[0]) || (bypass && !xf_e[p]);
                xf_second[p] <= (from_fifo && xq_b[0]) || (bypass && xf_e[p]);
            end
        end
        assign xf_sel[2*p] = xf_first[p];
        assign xf_sel[2*p+1] = xf_second[p];
    end
"""
    t=t[:a]+split+t[b:]
    if wide:
        t=t.replace('    b_t     xq_b;',"""    b_t     xq_b;
    // The queue carries two partial decodes. A waiting transfer pays no binary-to-one-hot decode on dequeue.
    localparam int LO=LP_LG/2;
    localparam int NH=1<<(LP_LG-LO);
    localparam int NL=1<<LO;
    wire [NL-1:0] incoming_lo, queued_lo;
    wire [NH-1:0] incoming_hi, queued_hi;
    assign incoming_lo = NL'(1) << xf_p[LO-1:0];
    assign incoming_hi = NH'(1) << xf_p[LP_LG-1:LO];""")
        t=t.replace('#(.W(LP_LG+1), .LG(LP_LG)) u_xq','#(.W(LP_LG+1+NL+NH), .LG(LP_LG)) u_xq').replace('.i_data({xf_p, xf_e[xf_p]})','.i_data({incoming_hi, incoming_lo, xf_p, xf_e[xf_p]})').replace('.o_data(xq_b)', '.o_data({queued_hi, queued_lo, xq_b})')
        t=t.replace("xq_v && xq_b[LP_LG:1] == lp_t'(p)",'xq_v && queued_hi[p / NL] && queued_lo[p % NL]')
    return t.replace('NB < 8 ? NB : 8;', 'NB < 4 ? NB : 4;')
def rx(t,wide):
    if wide:t=t.replace('CHUNK = 512;', 'CHUNK = 1024;')
    t=t.replace('    assign ev_seq  = gap && !asked && !hold;',"""    // Predict the three reasons to suppress the gap event in parallel.
    // The control inputs are available before the last parity group.
    wire allow_p = c_v && !c_err;
    wire explicit_num = c_kind == K_EXPL;
    wire explicit_ok = (pl_valid && c_num == want) || (allow_p && c_num == last);
    wire implicit_ok = step && (c_nop ? allow_p : pl_valid);
    wire plain_ok = explicit_num ? explicit_ok : implicit_ok;
    (* keep *) wire [3:0] miss_e, miss_p, nonzero;
    for (genvar part = 0; part < 4; part++) begin : event_decode
        localparam int W = CRC_W / 4;
        wire [W-1:0] a = rem0[part*W +: W];
        wire [W-1:0] b = rem1[part*W +: W];
        assign miss_e[part] = |((a ^ ref_e[part*W +: W]) | (b ^ ref_e[part*W +: W]));
        assign miss_p[part] = |((a ^ ref_p[part*W +: W]) | (b ^ ref_p[part*W +: W]));
        assign nonzero[part] = |(a | b);
    end
    (* keep *) wire event_e = !pl_valid || (|miss_e);
    (* keep *) wire event_p = !allow_p || (|miss_p);
    (* keep *) wire event_plain = !plain_ok || (|nonzero);
    assign ev_seq = gap && !asked && event_e && event_p && event_plain;""")
    assert 'event_plain' in t
    return t
def prepare(k):
    d=src/k
    d.mkdir()
    if k=='channel':
        (d/'src').mkdir()
        root=Path('../..')
        files=(root/'lay/chan/files.txt').read_text().split()+['rtl/lay/strip_boxes.sv']
        for f in files:shutil.copyfile(root/f,d/'src'/Path(f).name)
        syn=(src/'tileq/synth.ys').read_text().splitlines()
        syn[0]='read_slang --top hbf_base_die_ch --ignore-timing --allow-use-before-declare -DSYNTHESIS -G STAGES=0 '+' '.join('src/'+Path(f).name for f in files)
        syn[1]='synth -top hbf_base_die_ch -flatten -nofsm -noabc'
        syn.insert(2,'write_json glue.json')
        syn[4]=syn[4].replace('-D 900','-D 1000')
        syn.insert(-1,'write_json mapped.json')
        (d/'synth.ys').write_text('\n'.join(syn)+'\n')
    else:
        parent=src/('rx512' if k.startswith('evt') else 'tileq')
        shutil.copytree(parent/'src',d/'src')
        shutil.copyfile(parent/'synth.ys',d/'synth.ys')
        files=json.loads((parent/'rtl.json').read_text())
        f=d/'src'/('ucie_adapter_rx.sv' if k.startswith('evt') else 'hbf_rd_dir.sv')
        prev=f.read_text()
        t=rx(prev,k=='evtwide') if k.startswith('evt') else hbf(prev,k=='tagq')
        f.write_text(t)
        (d/'candidate.patch').write_text(''.join(difflib.unified_diff(prev.splitlines(True),t.splitlines(True),'a/'+f.name,'b/'+f.name)))
    (d/'rtl.json').write_text(json.dumps({f:sha(d/'src'/Path(f).name) for f in files},indent=2)+'\n')
    (d/'lib').symlink_to('../../flow/lib')
def run(k):
    d=src/k
    with (d/'synth.log').open('w') as log:
        r=sp.run(['yosys','-Q','-m',str(Path.home()/'.local/src/yosys-slang/build/slang.so'),'-s','synth.ys'],cwd=d,stdout=log,stderr=sp.STDOUT)
    (d/'synth.rc').write_text(str(r.returncode)+'\n')
    print(k,r.returncode,flush=True)
if __name__=='__main__':
    keys=['duoq','tagq','evt512','evtwide','channel']
    for k in keys:prepare(k)
    with cf.ThreadPoolExecutor(5) as pool:list(pool.map(run,keys))

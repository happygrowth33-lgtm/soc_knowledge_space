"""Create timing experiments in clean sibling directories. Keep the baseline RTL frozen."""
from pathlib import Path
import hashlib, difflib, json, re, shutil, subprocess as sp, concurrent.futures as cf,sys

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def rx(text,width):
    assert 1024%width==0
    body="""    // Split the two existing parity trees across the data capture edge.
    // Hold the partials on exactly the same cycles as the output flit.
    localparam int CHUNK = WIDTH_CONST;
    localparam int GROUPS = HALF_W / CHUNK;
    for (genvar h = 0; h < 2; h++) begin : split_crc
        wire [HALF_W-1:0] data_in = r_pl_data[h*HALF_W +: HALF_W];
        for (genvar j = 0; j < CRC_W; j++) begin : parity
            localparam logic [CRC_W-1:0] CRC_BIT = CRC_W'(1) << j;
            localparam logic [HALF_W-1:0] MASK = {CRC_BIT, CRC_ROWS[j][BODY_W-1:0]};
            logic [GROUPS-1:0] partial;
            for (genvar g = 0; g < GROUPS; g++) begin : slice
                always_ff @(posedge clk)
                    if (rx_open) partial[g] <= ^(data_in[g*CHUNK +: CHUNK] & MASK[g*CHUNK +: CHUNK]);
            end
            if (h == 0) assign rem0[j] = ^partial;
            else        assign rem1[j] = ^partial;
        end
    end
""".replace('WIDTH_CONST',str(width))
    return text[:text.index('    assign rem0')]+body+text[text.index('    assign plain'):]

def directory(text):
    head="""    // Direct grants avoid decoding a late binary winner back into 32 plane selects.
    logic [NP-1:0] ck_pick, sn_pick, xf_pick;
"""
    for g,cond in [('ck','ck_ld'),('sn','sn_ld'),('xf','xf_ld')]:
        any_name='xf_ld' if g=='xf' else g+'_any'
        head+=f"""    hbf_dir_grant #(.N(NP)) u_{g} (.clk, .rst_n, .req({g}_rq), .any({any_name}),
        .idx({g}_p), .pick({g}_pick), .advance({cond}));
"""
    text=text[:text.index('    hbf_rr #')]+head+text[text.index('    hbf_fifo #'):]
    for g in ('ck','sn','xf'):
        text=text.replace(f'{g}_p == lp_t\'(p)',f'{g}_pick[p]').replace(f'{g}_p == lp_t\'(P)',f'{g}_pick[P]')
        text=text.replace(f'{g}_e[{g}_p]',f'|({g}_e & {g}_pick)')
    tail="""
// This local arbiter is used only where advance retires the current winner.
// With no requests the original tree reports N-1. Preserve the inactive tag.
module hbf_dir_grant #(parameter int N=32) (
    input wire clk, rst_n, advance,
    input wire [N-1:0] req,
    output wire any,
    output wire [N-1:0] pick,
    output logic [$clog2(N)-1:0] idx
);
    localparam int LG = $clog2(N);
    logic [N-1:0] behind;
    wire [N-1:0] masked = req & behind;
    wire wrap = !(|masked);
    assign any = |req;
    for (genvar i=0; i<N; i++) begin : winner
        localparam logic [N-1:0] LOWER = (N'(1) << i) - 1'b1;
        wire first = req[i] && !(|(req & LOWER));
        wire later = masked[i] && !(|(masked & LOWER));
        assign pick[i] = later || (wrap && first) || (i == N-1 && !any);
        always_ff @(posedge clk or negedge rst_n)
            if (!rst_n) behind[i] <= 1'b0;
            else if (advance) behind[i] <= |(pick & LOWER);
    end
    always_comb begin
        idx = '0;
        for (int i=0; i<N; i++) idx |= {LG{pick[i]}} & LG'(i);
    end
endmodule
"""
    return text.replace('`default_nettype wire',tail+'`default_nettype wire')

def make(key):
    src=Path('stage/new')/dict(bank='reset',pick='read_q',rx64='rx',rx128='rx')[key]
    d=src.parent/key
    d.mkdir()
    (d/'lib').symlink_to('../../flow/lib')
    shutil.copytree(src/'src',d/'src')
    shutil.copyfile(src/'synth.ys',d/'synth.ys')
    fp='ucie_adapter_rx.sv' if key.startswith('rx') else 'hbf_rd_dir.sv'
    p=d/'src'/fp
    old=p.read_text()
    new=rx(old,int(key[2:])) if key.startswith('rx') else directory(old)
    p.write_text(new)
    (d/'candidate.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+fp,'b/'+fp)))
    hashes=json.loads((src/'rtl.json').read_text())
    for k in hashes:
        name=Path(k).name
        assert sha(src/'src'/name)==hashes[k],name
        hashes[k]=sha(d/'src'/name)
    (d/'rtl.json').write_text(json.dumps(hashes,indent=2)+'\n')
    with (d/'synth.log').open('w') as out:
        sp.run(['yosys','-Q','-m',str(Path.home()/'.local/src/yosys-slang/build/slang.so'),'-s','synth.ys'],cwd=d,stdout=out,stderr=sp.STDOUT,check=True,timeout=300)
    print(key,sha(d/'mapped.v'),flush=True)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as pool:list(pool.map(make,sys.argv[1:]))

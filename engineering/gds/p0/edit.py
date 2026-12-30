"""Generate the RTL under new build IDs. Preserve the reference bytes."""
from pathlib import Path
import json,hashlib,difflib,shutil,sys
root=Path('stage/new')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def mux(t):
    a=t.index('        if (i < ROW_W) begin : address')
    b=t.index('    // ------------------------------------------------------------ what the others see',a)
    return t[:a]+"""        // Compute the one-hot products locally, then reduce the lane groups.
        // The registered grant remains stable for the entire stalled offer.
        localparam int GROUP = NB < 8 ? NB : 8;
        localparam int GROUPS = NB / GROUP;
        (* keep *) wire [GROUPS-1:0] check_bits, sense_bits, transfer_bits;
        for (genvar g = 0; g < GROUPS; g++) begin : local_mux
            localparam int START = GROUP*g;
            wire [GROUP-1:0] value = column[START +: GROUP];
            if (i < ROW_W) begin : address
                assign check_bits[g] = |(value & ck_sel[START +: GROUP]);
            end else begin : unused
                assign check_bits[g] = 1'b0;
            end
            assign sense_bits[g] = |(value & sn_sel[START +: GROUP]);
            assign transfer_bits[g] = |(value & xf_sel[START +: GROUP]);
        end
        if (i < ROW_W) begin : address
            assign ck_row[i] = |check_bits;
            assign sn_row[i] = |sense_bits;
            assign xf_row[i] = |transfer_bits;
        end else begin : stage
            assign sn_lvl[i-ROW_W] = |sense_bits;
            assign xf_lvl[i-ROW_W] = |transfer_bits;
        end
    end

"""+t[b:]
def rr(t):
    a=t.index('    // lowest request')
    b=t.index('    always_ff @(posedge clk or negedge rst_n)',a)
    return t[:a]+"""    // Use a parallel prefix to determine whether an earlier lane won.
    logic [N-1:0] behind;
    wire [N-1:0] masked = req & behind;
    wire [N-1:0] after, first, chosen;
    assign any = |req;
    for (genvar i = 0; i < N; i++) begin : priority_lane
        if (i == 0) begin : at_zero
            assign first[i] = req[i];
            assign after[i] = masked[i];
        end else begin : after_zero
            assign first[i] = req[i] && !(|req[i-1:0]);
            assign after[i] = masked[i] && !(|masked[i-1:0]);
        end
    end
    assign chosen = |masked ? after : first;
    for (genvar j = 0; j < LG; j++) begin : index_bit
        wire [N-1:0] terms;
        for (genvar i = 0; i < N; i++) begin : lane
            assign terms[i] = ((i >> j) & 1) != 0 && chosen[i];
        end
        // The original pair tree returns N-1 when no request is active.
        assign idx[j] = !any || (|terms);
    end

"""+t[b:]
def make(key):
    rx=key.startswith('rx')
    parent='rx128' if rx else 'reset'
    dst=root/key
    dst.mkdir()
    shutil.copytree(root/parent/'src',dst/'src')
    src=root/('read_q' if key.endswith('q') else parent)
    shutil.copy(src/'synth.ys',dst/'synth.ys')
    if key.endswith('q'):(dst/'src/probe.sv').unlink()
    diffs=[]
    for f in sorted((dst/'src').glob('*.sv')):
        old=(src/'src'/f.name).read_text()
        t=f.read_text()
        if f.name=='ucie_adapter_rx.sv':t=t.replace('int CHUNK = 128;',f'int CHUNK = {int(key[2:])};')
        if f.name=='hbf_rd_dir.sv':t=mux(t)
        if f.name=='hbf_rr.sv' and key.startswith('tree'):t=rr(t)
        f.write_text(t)
        diffs.extend(difflib.unified_diff(old.splitlines(True),t.splitlines(True),'a/'+f.name,'b/'+f.name))
    (dst/'candidate.patch').write_text(''.join(diffs))
    inp=json.loads((src/'rtl.json').read_text())
    inputs={n:sha(dst/'src'/Path(n).name) for n in inp}
    assert len(inputs)==len(list((dst/'src').glob('*.sv')))
    (dst/'rtl.json').write_text(json.dumps(inputs,indent=2)+'\n')
for key in sys.argv[1:]:make(key)

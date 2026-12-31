"""Register partial selections, then OR the eight slices at the pins."""
from pathlib import Path as P
import difflib
src=P('s8/dir.py').read_text()
def adjust(t,pre):
    t=change(t,True)
    a=t.index('        if (i<ROW_W) begin : address')
    b=t.index('    // ------------------------------------------------------------ what the others see',a)
    return t[:a]+"""        // Export the reduction of eight local snapshots. Unused grants clear
        // on reset. Backpressure freezes every term in the affected row.
        localparam int W = NB<8 ? NB : 8;
        localparam int N = NB/W;
        logic [N-1:0] check_q, sense_q, transfer_q;
        for (genvar g=0; g<N; g++) begin : slice
            wire [W-1:0] data = bits[g*W +: W];
            always_ff @(posedge clk)
                if (!rst_n) begin
                    check_q[g] <= 1'b0;
                    sense_q[g] <= 1'b0;
                    transfer_q[g] <= 1'b0;
                end else begin
                    if (ck_ld) check_q[g] <= |(data & choose_ck[g*W +: W]);
                    if (sn_ld) sense_q[g] <= |(data & choose_sn[g*W +: W]);
                    if (xf_free) transfer_q[g] <= |(data & choose_xf[g*W +: W]);
                end
        end
        if (i<ROW_W) begin : address
            assign ck_row[i] = |check_q;
            assign sn_row[i] = |sense_q;
            assign xf_row[i] = |transfer_q;
        end else begin : level
            assign sn_lvl[i-ROW_W] = |sense_q;
            assign xf_lvl[i-ROW_W] = |transfer_q;
        end
    end

"""+t[b:]
def plane(d):
    f=d/'src/hbf_rd_plane.sv'
    old=f.read_text()
    t=old.replace('typedef enum logic [2:0] {S_FULL, S_CHK, S_CHKG, S_NEED, S_SENS, S_XFER, S_COPY} st_t;',"""// The full flag is a registered state bit. Every other encoding
    // has bit 3 clear, including the pending copy state.
    typedef enum logic [3:0] {S_CHK, S_CHKG, S_NEED, S_SENS, S_XFER, S_COPY, S_FULL=4'd8} st_t;""")
    t=t.replace("full[i] = st[i] == S_FULL;","full[i] = st[i][3];").replace('st[0] != S_FULL || st[1] != S_FULL','!st[0][3] || !st[1][3]')
    assert t!=old and 'S_FULL=4' in t
    f.write_text(t)
    (d/'plane.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),t.splitlines(True),'a/'+f.name,'b/'+f.name)))
exec(compile(src.replace('f.write_text(change(old,','plane(d)\n    f.write_text(adjust(old,').replace("['capq','pickq','pick0']","['slice0','sliceq']"),'dir.py','exec'))

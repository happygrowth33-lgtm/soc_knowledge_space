module prove_sense(input logic [31:0] sn_rq, sn_e, sn_behind, input logic sn_valid, rst_n, output logic ok);
    localparam int N=32, LG=5, NP=N, LP_LG=LG;
    typedef logic [4:0] lp_t;
    wire [31:0] req = sn_rq;
    logic any, sn_any;
    logic [31:0] sn_priority, sn_grant, sn_next;
    lp_t idx, sn_p;
    // lowest request as a tree of pairs, {found, index}
    function automatic logic [LG:0] lowest(input logic [N-1:0] r);
        logic [N-1:0]         a;
        logic [N-1:0][LG-1:0] x;
        a = r;
        x = '0;
        for (int l = 0; l < LG; l++)
            for (int i = 0; i < (N >> (l+1)); i++) begin
                x[i] = a[2*i] ? x[2*i] : (x[2*i+1] | LG'(1 << l));
                a[i] = a[2*i] | a[2*i+1];
            end
        return {a[0], x[0]};
    endfunction

    wire [N-1:0] behind = sn_behind;                       // the requests behind the last one served
    logic [LG:0]  lo, hi;
    assign hi  = lowest(req & behind);
    assign lo  = lowest(req);
    assign any = lo[LG];
    assign idx = hi[LG] ? hi[LG-1:0] : lo[LG-1:0];

    assign sn_priority = sn_rq & sn_behind;
    assign sn_any = |sn_rq;
    for (genvar p = 0; p < NP; p++) begin : sense_grant
        localparam logic [NP-1:0] LOWER = (NP'(1) << p) - 1'b1;
        assign sn_grant[p] = (sn_priority[p] && !(|(sn_priority & LOWER))) ||
                             (sn_rq[p] && !(|(sn_rq & LOWER)) && !(|sn_priority));
        assign sn_next[p] = |(sn_grant & LOWER);
    end
    always_comb begin
        sn_p = '0;
        for (int p = 0; p < NP; p++)
            sn_p |= {LP_LG{sn_grant[p]}} & lp_t'(p);
    end

    logic [31:0] old_go,new_go,old_d,new_d;
    wire old_ld=any && !sn_valid;
    wire new_ld=sn_any && !sn_valid;
    always_comb begin
        for (int p=0;p<32;p++) begin
            old_go[p]=old_ld && idx==lp_t'(p);
            new_go[p]=!sn_valid && sn_grant[p];
            old_d[p]=rst_n && (old_ld ? p>int'(idx) : sn_behind[p]);
            new_d[p]=rst_n && (new_ld ? sn_next[p] : sn_behind[p]);
        end
        ok=(any==sn_any) && (old_ld==new_ld) && (old_go==new_go) && (old_d==new_d) &&
           (!new_ld || {idx,sn_e[idx]}=={sn_p,|(sn_grant & sn_e)});
    end
endmodule

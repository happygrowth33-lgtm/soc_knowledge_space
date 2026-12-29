// Full 32-plane read directory. Each round consumes one slot in every plane.
// Linux holds control[17] high to reset and then releases it with a stable seed.
`default_nettype none
module probe(input wire clk, input wire reset, input wire [31:0] control, output wire [31:0] status);
    wire rst_n = !(reset || control[17]);
    wire [15:0] seed = control[15:0];
    logic [15:0] prng;
    logic [14:0] cycles;
    logic [7:0] error;
    logic [6:0] issued, sensed, completed;
    logic [63:0] checks, senses, transfers;
    logic [31:0] data_ready;
    logic finished;
    wire [5:0] request = {issued[4:0] ^ seed[4:0], ~issued[5]};
    wire active = !finished && issued < 64 && (issued < 32 || completed >= 32);
    // Invalidate the previous tag, cancel a deliberately wrong request,
    // then issue the correct one. Use exactly the same interface on the FPGA.
    logic [1:0] phase;
    logic [3:0] cancel;
    logic accepted_q, accepted_qq;
    logic [63:0] retried;
    wire inv = active && phase == 0;
    wire offer = active && phase != 0;
    wire accept = active && phase == 2;
    wire [3:0] port_bit = 4'b1 << issued[1:0];
    function automatic logic [15:0] address(input logic [5:0] tag);
        return seed ^ {tag,tag[3:0],tag[0],tag[5:1]};
    endfunction
    function automatic logic [2:0] stage(input logic [5:0] tag);
        return (seed[10:8] ^ tag[5:3] ^ tag[2:0]) & 3'd3;
    endfunction

    wire la_valid, la_ok, la_e, ck_valid, sn_valid, xf_valid, any_held, ev_batch;
    wire [1:0] la_port;
    wire [5:0] ck_b, sn_b, xf_b;
    wire [15:0] ck_row, sn_row, xf_row;
    wire [2:0] sn_lvl, xf_lvl;
    wire [6:0] g2_info;
    wire [31:0] rd_pend, rd_lat;
    wire [63:0] pgo;
    wire ck_take = prng[0] || prng[3];
    wire sn_take = prng[1] || prng[5];
    // Build up a queue in round one. Round two admits immediate bypass.
    wire xf_take = sensed >= 12 && (sensed >= 32 || (prng[2] && prng[6]));
    logic kr_valid, fe_valid, g1_valid, g2_valid;
    logic [5:0] kr_b, fe_b, g1_b, g2_b;
    logic [5:0] req_q, req_qq;
    wire [15:0] row_in = inv ? address(request ^ 6'd1) :
                         accept ? address(request) : address(request) ^ 16'hc303;
    wire [20:0] page_in = {row_in,request[5:1]};
    wire wrong_level = fe_valid && !retried[fe_b];
    wire [2:0] stage_in = stage(request);

    hbf_rd_dir #(.PL_LG(7),.BLK_LG(10),.NP_Q(0),.LAT_Q(0)) dir (
        .clk,.rst_n,.cfg_retry_host(1'b0),.cfg_max_lvl(3'd7),.cfg_gather(1'b0),.go_all(1'b0),
        .any_held,.ev_batch,.l1_valid(offer),.l1_inv(inv),.l1_blk(1'b0),.lr_void(cancel),
        .l1_port(issued[1:0]),.l1_page(page_in),.l1_stage(stage_in),.l1_batch(1'b0),
        .la_valid,.la_ok,.la_e,.la_port,.g1_valid,.g1_b,.g1_last(1'b1),.g2_info,
        .np_idle(~data_ready),.np_data(data_ready),.wr_busy(32'd0),.rd_pend,.rd_lat,
        .ck_valid,.ck_b,.ck_row,.ck_take,.kr_valid,.kr_b,.kr_retired(1'b0),.kr_over(1'b0),
        .kr_blank(1'b0),.kr_pend(1'b0),.kr_part(1'b0),.sn_valid,.sn_b,.sn_row,.sn_lvl,.sn_take,
        .xf_valid,.xf_b,.xf_row,.xf_lvl,.xf_take,.fe_valid,.fe_b,.fe_last(1'b1),.fe_bad(wrong_level),
        .fe_copy(1'b0),.dd_valid(1'b0),.dd_retire(1'b0),.dd_b(6'd0),.pgo);

    // The checker runs in hardware as well as simulation. Score every presented
    // row during a stall and check each tag exactly once on acceptance.
    always_ff @(posedge clk) begin
        if (!rst_n) begin
            prng <= seed | 16'h0001;
            phase <= 0;
            cancel <= 0;
            accepted_q <= 0;
            accepted_qq <= 0;
            retried <= 0;
            cycles <= 0;
            error <= 0;
            issued <= 0;
            sensed <= 0;
            completed <= 0;
            data_ready <= 0;
            checks <= 0;
            senses <= 0;
            transfers <= 0;
            finished <= 0;
            kr_valid <= 0;
            fe_valid <= 0;
            g1_valid <= 0;
            g2_valid <= 0;
        end else if (!finished) begin
            prng <= {prng[14:0],prng[15]^prng[13]^prng[12]^prng[10]};
            cycles <= cycles + 1'b1;
            req_q <= request;
            req_qq <= req_q;
            if (active) phase <= accept ? 0 : phase + 1'b1;
            cancel <= accept ? prng[3:0] & ~port_bit : prng[3:0] | port_bit;
            accepted_q <= accept;
            accepted_qq <= accepted_q;
            if (la_valid != accepted_qq) error[0] <= 1;
            if (accept) issued <= issued + 1'b1;
            if (la_valid && (!la_ok || la_e != req_qq[0] || la_port != (req_qq[2:1]^seed[1:0])))
                error[0] <= 1;
            if (ck_valid && ck_row != address(ck_b)) error[1] <= 1;
            if (sn_valid && {sn_row,sn_lvl} != {address(sn_b),stage(sn_b)+3'(retried[sn_b])}) error[2] <= 1;
            if (xf_valid && {xf_row,xf_lvl} != {address(xf_b),stage(xf_b)+3'(retried[xf_b])}) error[3] <= 1;
            kr_valid <= ck_valid && ck_take;
            kr_b <= ck_b;
            if (ck_valid && ck_take) begin
                if (checks[ck_b]) error[4] <= 1;
                checks[ck_b] <= 1;
            end
            if (sn_valid && sn_take) begin
                if (!checks[sn_b] || senses[sn_b]) error[4] <= 1;
                senses[sn_b] <= 1;
                data_ready[sn_b[5:1]] <= 1;
                if (!retried[sn_b]) sensed <= sensed + 1'b1;
            end
            fe_valid <= xf_valid && xf_take;
            fe_b <= xf_b;
            if (xf_valid && xf_take) begin
                if (!senses[xf_b] || transfers[xf_b]) error[4] <= 1;
                transfers[xf_b] <= 1;
                data_ready[xf_b[5:1]] <= 0;
            end
            // The first fill must trigger exactly one retry at level + 1.
            if (wrong_level) begin
                retried[fe_b] <= 1;
                senses[fe_b] <= 0;
                transfers[fe_b] <= 0;
            end
            g1_valid <= fe_valid && !wrong_level;
            g1_b <= fe_b;
            g2_valid <= g1_valid;
            g2_b <= g1_b;
            if (g2_valid) begin
                if (g2_info != {stage(g2_b)+3'd1,4'd0}) error[5] <= 1;
                completed <= completed + 1'b1;
            end
            if (completed == 64) begin
                if (!(&checks && &retried && &senses && &transfers && &pgo) || |rd_pend || |rd_lat || any_held || ev_batch)
                    error[6] <= 1;
                finished <= 1;
            end
            if (cycles == 15'd8191) begin
                error[7] <= 1;
                finished <= 1;
            end
        end
    end
    assign status = {finished, |error, error, completed, cycles};
endmodule
`default_nettype wire

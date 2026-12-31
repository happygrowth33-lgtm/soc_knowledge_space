// 64 clocks per test. A and B occupy both slots, with B the younger.
// A failed read can be retried at a later stage unless its tag was invalidated.
`default_nettype none
module probe(input wire clk, input wire reset, input wire [31:0] control,
             output wire [31:0] status);
    wire clear = reset || control[17];
    logic [15:0] seed;
    logic [6:0] step;
    logic [14:0] signature;
    logic [3:0] fault;
    logic entry;
    wire [2:0] kind = seed[2:0];
    wire [2:0] initial_level = {1'b0,seed[4:3]} + 3'd1;
    wire [2:0] later_level = initial_level + (kind==7 ? 3'd0 : 3'd1);
    wire [15:0] a = seed ^ 16'h0001;
    wire [15:0] b = seed;
    wire [15:0] c = seed ^ 16'h0400;
    wire [15:0] d = seed ^ 16'h0800;
    wire alternate = kind==1 || kind==2;
    wire must_restart = kind==0 || kind==1 || kind==3;
    wire [2:0] expected = must_restart ? 3'd0 : later_level;
    logic [15:0] address;
    logic [2:0] stage, check_level;
    logic [6:0] phase;
    logic issue, inject_bad, invalidate, block_mode;
    always_comb begin
        address=b;
        stage=0;
        check_level=0;
        issue=1;
        inject_bad=0;
        invalidate=0;
        block_mode=0;
        if (step<12) begin
            phase=step;
            address=a;
            inject_bad=1;
        end else if (step<24) begin
            phase=step-12;
            stage=initial_level;
            check_level=initial_level;
            inject_bad=kind!=6;
        end else if (step<28) begin
            phase=step-24;
            issue=0;
            invalidate=1;
            // A page, B page, both slots together, or a distinct erase block.
            block_mode=(kind<3 || kind==5);
            address=kind==4 ? a : kind==5 ? c : b;
        end else if (step<40) begin
            phase=step-28;
            issue=alternate;
            address=c;
        end else if (step<52) begin
            phase=step-40;
            issue=kind==2;
            address=d;
        end else begin
            phase=step-52;
            issue=step<64;
            stage=later_level;
            check_level=expected;
        end
    end

    wire a_hit, a_yes, a_room, a_e;
    wire ck_rq, sn_rq, xf_rq, ck_e, sn_e, xf_e;
    wire [1:0] full, bad, over, dead;
    wire [1:0][1:0] err;
    wire rd_pend, rd_lat, held_any;
    wire [1:0][15:0] rows;
    wire [1:0][2:0] levels;
    wire [1:0] completed = issue && phase==8 ? (entry ? 2'd2 : 2'd1) : 2'd0;
    // Drive the two-cycle question, lookup, array and fill interfaces.
    // All requests should allocate, including the later-level requests that
    // still match a valid, failed page. The checker observes external outputs.
    (* DONT_TOUCH="yes" *) hbf_rd_plane #(.ROW_W(16),.BLK_LG(10),.CNT_W(8),.NP_Q(1)) plane (
        .clk(clk),.rst_n(!clear),.cfg_retry_host(1'b1),.cfg_max_lvl(3'd7),
        .cfg_gather(1'b0),.go_all(1'b0),
        .n_row(address),.n_blk(block_mode),.n_stage(stage),
        .q_ask(issue && phase==1),.q_inv(invalidate && phase==1),.q_twin(1'b0),
        .q_row(address),.q_stage(stage),.q_batch(1'b0),.q_queued(1'b0),
        .a_hit(a_hit),.a_yes(a_yes),.a_room(a_room),.a_e(a_e),.done(completed),
        .np_idle(!(issue && (phase==5 || phase==6))),.np_data(issue && phase==5),
        .wr_busy(1'b0),.rd_pend(rd_pend),.rd_lat(rd_lat),
        .ck_rq(ck_rq),.sn_rq(sn_rq),.xf_rq(xf_rq),.ck_e(ck_e),.sn_e(sn_e),.xf_e(xf_e),
        .ck_ld(ck_rq && issue && phase==2),.sn_ld(sn_rq && issue && phase==4),
        .xf_ld(xf_rq && issue && phase==6),
        .kr_valid(issue && phase==3),.kr_e(entry),.kr_retired(1'b0),.kr_over(1'b0),
        .kr_blank(1'b0),.kr_pend(1'b0),.kr_part(1'b0),
        .fe_valid(issue && phase==7),.fe_e(entry),.fe_last(1'b1),.fe_bad(inject_bad),
        .dd_valid(1'b0),.dd_e(1'b0),.full(full),.held_any(held_any),
        .row(rows),.lvl(levels),.over(over),.err(err),.bad(bad),.dead(dead)
    );
    wire [15:0] sampled_row=rows[sn_e];
    wire [2:0] sampled_level=levels[sn_e];
    wire [3:0] errors;
    assign errors[0] = issue && phase==1 && (!a_room || a_hit || a_yes);
    assign errors[1] = ck_rq!=(issue && phase==2) || sn_rq!=(issue && phase==4)
                       || xf_rq!=(issue && phase==6) || (ck_rq && ck_e!=entry)
                       || (sn_rq && sn_e!=entry) || (xf_rq && xf_e!=entry);
    assign errors[2] = sn_rq && (sampled_row!=address || sampled_level!=check_level);
    // The plane is busy from allocation through fill. Array occupancy
    // starts with the sense grant. Exercise both buffers and all status bits.
    assign errors[3] = held_any || rd_pend!=(issue && phase>=2 && phase<=7)
                       || rd_lat!=(issue && phase>=5 && phase<=7)
                       || (issue && phase==8 && (!full[entry] || bad[entry]!=inject_bad
                           || over[entry] || dead[entry] || err[entry]!=0));
    always_ff @(posedge clk) begin
        if (clear) begin
            seed<=control[15:0];
            step<=0;
            entry<=0;
            fault<=0;
            signature<=15'h6243;
        end else if (step<64) begin
            step<=step+1'b1;
            if (issue && phase==1) entry<=a_e;
            fault<=fault | errors;
            if (sn_rq) signature<={signature[10:0],signature[14:11]} ^
                     sampled_row[14:0] ^ {sampled_row[15],11'd0,sampled_level};
        end
    end
    assign status = step==64 ? {1'b1,5'b0,fault,step,signature} : 32'd0;
endmodule
`default_nettype wire

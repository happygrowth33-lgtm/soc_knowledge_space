`timescale 1ns/1ps
`default_nettype none
module compare_tb;
    bit clk = 0;
    bit reset = 1;
    logic [31:0] control;
    wire [31:0] status;
    always #5 clk = ~clk;
    probe u(.clk,.reset,.control,.status);

    // Previous RTL driven by exactly the same inputs. Control, all three
    // grant payloads, per-plane state, and read status must agree each cycle.
    wire [5:0] ck_b, sn_b, xf_b;
    wire [15:0] ck_row, sn_row, xf_row;
    wire [2:0] sn_lvl, xf_lvl;
    wire ck_valid, sn_valid, xf_valid, la_valid, la_ok, la_e, any_held, ev_batch;
    wire [1:0] la_port;
    wire [6:0] g2_info;
    wire [63:0] pgo;
    wire [31:0] rd_pend, rd_lat;
    hbf_rd_dir_reference #(.PL_LG(7),.BLK_LG(10),.NP_Q(0),.LAT_Q(0)) ref_dir (
        .clk,.rst_n(u.rst_n),.cfg_retry_host(1'b0),.cfg_max_lvl(3'd7),.cfg_gather(1'b0),.go_all(1'b0),
        .any_held,.ev_batch,.l1_valid(u.offer),.l1_inv(u.inv),.l1_blk(1'b0),.lr_void(u.cancel),
        .l1_port(u.issued[1:0]),.l1_page(u.page_in),.l1_stage(u.stage_in),.l1_batch(1'b0),
        .la_valid,.la_ok,.la_e,.la_port,.g1_valid(u.g1_valid),.g1_b(u.g1_b),.g1_last(1'b1),.g2_info,
        .np_idle(~u.data_ready),.np_data(u.data_ready),.wr_busy(32'd0),.rd_pend,.rd_lat,
        .ck_valid,.ck_b,.ck_row,.ck_take(u.ck_take),.kr_valid(u.kr_valid),.kr_b(u.kr_b),
        .kr_retired(1'b0),.kr_over(1'b0),.kr_blank(1'b0),.kr_pend(1'b0),.kr_part(1'b0),
        .sn_valid,.sn_b,.sn_row,.sn_lvl,.sn_take(u.sn_take),.xf_valid,.xf_b,.xf_row,.xf_lvl,
        .xf_take(u.xf_take),.fe_valid(u.fe_valid),.fe_b(u.fe_b),.fe_last(1'b1),.fe_bad(u.wrong_level),
        .fe_copy(1'b0),.dd_valid(1'b0),.dd_retire(1'b0),.dd_b(6'd0),.pgo);

    integer base_seed, n, stalls, bypass, queued, cycles;
    always @(negedge clk) if (u.rst_n && !u.finished) begin
        cycles = cycles + 1;
        if ({ck_valid,sn_valid,xf_valid,la_valid,pgo,rd_pend,rd_lat,any_held,ev_batch} !==
            {u.ck_valid,u.sn_valid,u.xf_valid,u.la_valid,u.pgo,u.rd_pend,u.rd_lat,u.any_held,u.ev_batch})
            $fatal(1,"control diverged");
        if (la_valid && {la_ok,la_e,la_port} !== {u.la_ok,u.la_e,u.la_port}) $fatal(1,"lookup diverged");
        if (ck_valid && {ck_b,ck_row} !== {u.ck_b,u.ck_row}) $fatal(1,"CK diverged");
        if (sn_valid && {sn_b,sn_row,sn_lvl} !== {u.sn_b,u.sn_row,u.sn_lvl}) $fatal(1,"SN diverged");
        if (xf_valid && {xf_b,xf_row,xf_lvl} !== {u.xf_b,u.xf_row,u.xf_lvl}) $fatal(1,"XF diverged");
        if (u.g2_valid && g2_info !== u.g2_info) $fatal(1,"read response diverged");
        if (xf_valid && !u.xf_take) stalls = stalls + 1;
        if (u.dir.xf_free && u.dir.xq_v) queued = queued + 1;
        if (u.dir.xf_free && !u.dir.xq_v && u.dir.xf_ld) bypass = bypass + 1;
    end
    integer cancels=0, replies=0, retries=0, invalidations=0, fills=0, overlaps=0;
    logic [3:0] ports;
    logic [63:0] tags;
    always @(posedge clk) if (u.rst_n && !u.finished) begin
        if (u.inv) invalidations=invalidations+1;
        if (u.offer && !u.accept) begin
            cancels=cancels+1;
            ports[u.issued[1:0]]=1;
        end
        if (u.la_valid) replies=replies+1;
        if (u.wrong_level) begin
            retries=retries+1;
            tags[u.fe_b]=1;
        end
        if (u.fe_valid) fills=fills+1;
        if (u.inv && u.fe_valid) overlaps=overlaps+1;
    end
    initial begin
        ports=0; tags=0;
        if (!$value$plusargs("base=%d",base_seed)) base_seed=0;
        stalls=0; bypass=0; queued=0; cycles=0;
        control=0;
        repeat (4) @(negedge clk);
        for (n=0; n<64; n=n+1) begin
            // Keep GPIO changes off the falling edge used by the comparator.
            #1;
            reset = 0;
            control=32'h00020000 | (((n+base_seed)*32'h9e37+32'h15a3)&32'hffff);
            repeat (4) @(negedge clk);
            if (status !== 0) $fatal(1,"reset %x",status);
            #1;
            control[17] = 0;
            repeat (9000) begin
                @(negedge clk);
                if (status[31]) break;
            end
            if (status[31:15] !== {1'b1,9'd0,7'd64}) $fatal(1,"seed %x status %x",control,status);
            $display("DIR_CASE seed=%04x status=%08x",control[15:0],status);
        end
        if (queued==0 || bypass==0 || stalls==0) $fatal(1,"missing queue coverage");
        if (cancels!=4096 || replies!=4096 || invalidations!=4096 || retries!=4096 ||
            fills!=8192 || overlaps==0 || !(&ports) || !(&tags)) $fatal(1,"coverage incomplete");
        $display("STRESS base=%0d invalidations=%0d cancelled=%0d accepted=%0d retries=%0d fills=%0d simultaneous_inv_fill=%0d",
                 base_seed,invalidations,cancels,replies,retries,fills,overlaps);
        $display("DIR_PASS seeds=64 completions=4096 cycles=%0d queued=%0d bypass=%0d stalls=%0d",
                 cycles,queued,bypass,stalls);
        $finish;
    end
endmodule
`default_nettype wire

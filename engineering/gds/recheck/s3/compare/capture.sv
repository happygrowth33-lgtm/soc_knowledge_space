`timescale 1ns/1ps
module rx_compare;
    import ucie_adapter_pkg::*;
    logic clk = 0, rst_n = 0;
    always #5 clk = !clk;
    logic r_pl_valid, r_pl_error, link_up, rx_open, ack_sent;
    logic [FLIT_W-1:0] r_pl_data;
    typedef struct packed {
        logic pl_valid;
        logic [FLIT_W-1:0] pl_data;
        logic pl_flit_cancel, rx_idle, heard;
        logic [7:0] last;
        logic nak, due, ack_v, ack_nak;
        logic [7:0] ack_num;
        logic ev_good, ev_crc, ev_seq;
        logic [15:0] rem0, rem1;
    } sample_t;
`define PORTS(X) .clk, .rst_n, .r_pl_valid, .r_pl_data, .r_pl_error, .link_up, .rx_open, .ack_sent, \
    .pl_valid(X.pl_valid), .pl_data(X.pl_data), .pl_flit_cancel(X.pl_flit_cancel), .rx_idle(X.rx_idle), \
    .heard(X.heard), .last(X.last), .nak(X.nak), .due(X.due), .ack_v(X.ack_v), .ack_nak(X.ack_nak), \
    .ack_num(X.ack_num), .ev_good(X.ev_good), .ev_crc(X.ev_crc), .ev_seq(X.ev_seq)
    wire sample_t baseline, word64, word128;
    test_rx reference (`PORTS(baseline));
    test_rx64 unit64 (`PORTS(word64));
    test_rx128 unit128 (`PORTS(word128));
    assign baseline.rem0=reference.rem0;
    assign baseline.rem1=reference.rem1;
    assign word64.rem0=unit64.rem0;
    assign word64.rem1=unit64.rem1;
    assign word128.rem0=unit128.rem0;
    assign word128.rem1=unit128.rem1;
    int file_out;
    int count, seed, good, bad, replay, cancel, paused, plain_count, numbered, seqerr;
    logic [31:0] x;
    logic [7:0] wanted;
    logic [15:0] tag;
    logic [FLIT_W+31:0] stimulus [0:4095];
    string file_name;
    initial begin
        if (!$value$plusargs("seed=%d",seed)) seed=1;
        file_name=$sformatf("stimulus_%0d.hex",seed);
        $readmemh(file_name,stimulus);
        file_out=$fopen($sformatf("frames_%0d.hex",seed),"w");
        good=0;bad=0;cancel=0;paused=0;replay=0;plain_count=0;numbered=0;seqerr=0;
        link_up=0;rx_open=1;r_pl_data='0;r_pl_valid=0;r_pl_error=0;ack_sent=0;
        repeat(5) @(negedge clk);
        for (count=0;count<4096;count++) begin
            rst_n=(count%1024)>=3;
            link_up=rst_n && (count%257!=0);
            {x,r_pl_data}=stimulus[count];
            r_pl_valid=x[12:10]!=0;
            rx_open=x[6:4]!=0;
            ack_sent=x[14:13]==0;
            r_pl_error=x[19:15]==0;
            x=r_pl_data[FLIT_W-1 -: 32];
            wanted=seq_next(baseline.last);
            if (count%11==1) begin wanted=baseline.last;replay++;end
            if (count%11==2) wanted=seq_next(wanted);
            r_pl_data[HDR_W-1:0]=hdr_build(count%13==1?PID_NOP:PID_DATA,
                count%17==3?K_NAK:(count%17==4?K_ACK:K_EXPL), wanted);
            tag=count%2==0 ? 16'b0 : crc_num(wanted);
            if (tag==0) plain_count++;else numbered++;
            r_pl_data[BODY_W +: CRC_W]=crc_body(r_pl_data[0 +: BODY_W]) ^ tag;
            r_pl_data[HALF_W+BODY_W +: CRC_W]=crc_body(r_pl_data[HALF_W +: BODY_W]) ^ tag;
            if (count%7==0) r_pl_data[x[10:0]]=~r_pl_data[x[10:0]];
            if (!rx_open) paused++;
            @(negedge clk);
            $fdisplay(file_out,"%h",{rst_n,r_pl_valid,r_pl_error,link_up,rx_open,ack_sent,r_pl_data,baseline[$bits(sample_t)-1:32]});
            if ($isunknown(baseline)) $fatal(1,"unknown reference on cycle %d",count);
            if (word64 !== baseline || word128 !== baseline)
                $fatal(1,"RX differs on cycle %d rem=%x:%x/%x:%x/%x:%x",count,
                    baseline.rem0,baseline.rem1,word64.rem0,word64.rem1,word128.rem0,word128.rem1);
            if(baseline.ev_good)good++;
            if(baseline.ev_crc)bad++;
            if(baseline.pl_flit_cancel)cancel++;
            if(baseline.ev_seq)seqerr++;
        end
        if(good==0||bad==0||cancel==0||paused==0||seqerr==0) $fatal(1,"missing stimulus");
        $display("RX_PASS seed=%0d cycles=%0d plain=%0d numbered=%0d accepted=%0d crc_or_framing=%0d cancels=%0d seq_errors=%0d paused=%0d repeats=%0d",seed,count,plain_count,numbered,good,bad,cancel,seqerr,paused,replay);
        $fclose(file_out);
        $finish;
    end
endmodule

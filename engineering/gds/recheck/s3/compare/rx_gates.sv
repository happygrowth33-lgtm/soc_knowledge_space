`timescale 1ns/1ps
module rx_gates;
    logic clk=0, rst_n=0, r_pl_valid=0, r_pl_error=0, link_up=0, rx_open=1, ack_sent=0;
    logic [2047:0] r_pl_data='0;
    always #5 clk=~clk;
    wire pl_valid,pl_flit_cancel,rx_idle,heard,nak,due,ack_v,ack_nak,ev_good,ev_crc,ev_seq;
    wire [2047:0] pl_data;
    wire [7:0] last,ack_num;
    ucie_adapter_rx dut(.*);
    wire [2074:0] outword={pl_valid,pl_data,pl_flit_cancel,rx_idle,heard,last,nak,due,ack_v,ack_nak,ack_num,ev_good,ev_crc,ev_seq};
    reg [2074:0] expected;
    reg [4128:0] stream[0:4095];
    integer i;
    initial begin
        $readmemh("frames.hex",stream);
        repeat(5) @(negedge clk);
        for(i=0;i<4096;i=i+1)begin
            {rst_n,r_pl_valid,r_pl_error,link_up,rx_open,ack_sent,r_pl_data,expected}=stream[i];
            @(negedge clk);
            if (outword !== expected || (^outword) === 1'bx)
                $fatal(1,"RX mismatch cycle %0d payload=%0d expected_ctl=%h actual_ctl=%h",i,
                       expected[2073:26]!==pl_data,expected[25:0],outword[25:0]);
        end
        $display("GATE_RX_PASS cycles=4096 pins=2075");
        $finish;
    end
endmodule

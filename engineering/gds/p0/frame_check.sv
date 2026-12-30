module frame_check(input wire clk, input wire [4128:0] frame, output wire match);
wire rst_n,r_pl_valid,r_pl_error,link_up,rx_open,ack_sent; wire [2047:0] r_pl_data;
assign {rst_n,r_pl_valid,r_pl_error,link_up,rx_open,ack_sent,r_pl_data}=frame[4128:2075];
    wire pl_valid,pl_flit_cancel,rx_idle,heard,nak,due,ack_v,ack_nak,ev_good,ev_crc,ev_seq;
    wire [2047:0] pl_data;
    wire [7:0] last,ack_num;
    ucie_adapter_rx dut(.*);
    wire [2074:0] outword={pl_valid,pl_data,pl_flit_cancel,rx_idle,heard,last,nak,due,ack_v,ack_nak,ack_num,ev_good,ev_crc,ev_seq};
assign match=(outword==frame[2074:0]); endmodule

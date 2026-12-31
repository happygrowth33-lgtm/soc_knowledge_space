// 8 independent 64-cycle sequences. Reset control before each start.
module probe(input wire clk,reset,input wire [31:0] control,output wire [31:0] status);
  (* rom_style="block" *) reg [4128:0] memory[0:511];
  initial $readmemh("frames.mem",memory);
  wire clear = reset || control[17];
  logic [6:0] count,checked;
  logic [7:0] good_count,seq_count;
  logic [4128:0] frame,fetch;
  logic start,valid,compare,check;
  logic [2074:0] expected,difference;
  logic good_bit,seq_bit,error;
  wire [8:0] addr={control[2:0],count[5:0]};
  always_ff @(posedge clk) begin
    fetch<=memory[addr];
    frame<=fetch;
  end
  wire rst_n= !clear && (valid ? frame[4128] : count>=64);
  wire r_pl_valid=valid && frame[4127];
  wire r_pl_error=valid && frame[4126];
  wire link_up=valid && frame[4125];
  wire rx_open=!valid || frame[4124];
  wire ack_sent=valid && frame[4123];
  wire [2047:0] r_pl_data=valid ? frame[4122:2075] : '0;
  wire pl_valid,pl_flit_cancel,rx_idle,heard,nak,due,ack_v,ack_nak,ev_good,ev_crc,ev_seq;
  wire [2047:0] pl_data;
  wire [7:0] last,ack_num;
  ucie_adapter_rx dut(.*);
  wire [2074:0] observed={pl_valid,pl_data,pl_flit_cancel,rx_idle,heard,last,nak,due,ack_v,ack_nak,ack_num,ev_good,ev_crc,ev_seq};
  always_ff @(posedge clk) begin
    if(clear) begin
      count<=0; checked<=0; start<=0; valid<=0; compare<=0; check<=0;
      error<=0; good_count<=0; seq_count<=0;
    end else begin
      if(count<64) count<=count+1'b1;
      start<=count<64; valid<=start; compare<=valid; check<=compare;
      if (check) begin
        checked<=checked+1'b1;
        error<=error || (|difference);
        good_count<=good_count+{7'b0,good_bit};
        seq_count<=seq_count+{7'b0,seq_bit};
      end
    end
    expected<=frame[2074:0] ^ {2074'b0,control[8] && !start};
    difference<=observed ^ expected;
    good_bit<=ev_good;
    seq_bit<=ev_seq;
  end
  assign status={checked==64,error,6'b0,1'b0,checked,seq_count,good_count};
endmodule

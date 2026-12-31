`timescale 1ns/1ps
module test;
  logic clk=0,reset=1;
  logic [31:0] control=32'h20000;
  wire [31:0] status;
  probe u(.*);
  always #10 clk=~clk;
  initial begin
    repeat (8) @(negedge clk);
    reset=0;
    for (integer mode=0;mode<2;mode++) for(integer i=0;i<8;i++) begin
      control=32'h20000+mode*256+i;
      repeat(8) @(negedge clk);
      if(status!==0) $fatal(1,"reset");
      control=mode*256+i;
      repeat(83) @(negedge clk);
      $display("RX_PROBE mode=%0d seed=%0d word=%08x",mode,i+1,status);
      if (status[31]!==1'b1 || status[30]!==mode[0] || status[23:16]!==64 || $isunknown(status)) $fatal(1,"unexpected");
    end
    $finish;
  end
endmodule

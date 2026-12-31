`ifdef HBF_ASAP7_BANKS
module BUFx4_ASAP7_75t_R(input wire A, output wire Y);
    assign Y=A;
endmodule
`endif
module check;
    bit clk=0;
    logic [31:0] control;
    wire [31:0] status;
    probe dut(clk,1'b0,control,status);
    always #5 clk = ~clk;
    initial begin
        for (int i=0; i<512; i++) begin
            control = 32'h20000 | ((32'h15a3+i*32'h9e37) & 32'hffff);
            repeat (3) @(negedge clk);
            if (status !== 0) $fatal(1,"reset");
            control[17]=0;
            repeat (65) begin
                if (status !== 0) $fatal(1,"early");
                @(negedge clk);
            end
            if (status[31:15] !== 17'h10040 || $isunknown(status)) $fatal(1,"capture");
            $display("REGION_CASE seed=%04x status=%08x",control[15:0],status);
        end
        $display("REGION_PASS seeds=512 check_steps=32768");
        $finish;
    end
endmodule

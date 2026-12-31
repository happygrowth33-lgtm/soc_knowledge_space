// Capture a known defect on the synchronized design. Only an exact replay is accepted.
module check;
    bit clk=0;
    logic [31:0] control;
    wire [31:0] status;
    probe dut(clk,1'b0,control,status);
    always #5 clk = ~clk;
    int mismatches[0:7];
    logic [16:0] expected;
    initial begin
        for (int k=0; k<8; k++) mismatches[k]=0;
        for (int i=0; i<512; i++) begin
            control = 32'h20000 | ((32'h15a3+i*32'h9e37) & 32'hffff);
            repeat (3) @(negedge clk);
            if (status !== 0) $fatal(1,"reset");
            control[17]=0;
            repeat (64) begin
                if (status !== 0) $fatal(1,"early");
                @(negedge clk);
            end
            expected = (control[2:0] inside {0,1,3}) ? 17'h10240 : 17'h10040;
            if (status[31:15] !== expected || $isunknown(status)) $fatal(1,"sync seed=%04x status=%08x",control[15:0],status);
            if (status[24]) mismatches[control[2:0]]++;
            $display("SYNC_CASE seed=%04x status=%08x",control[15:0],status);
        end
        for (int k=0; k<8; k++)
            if (mismatches[k] != ((k inside {0,1,3}) ? 64 : 0)) $fatal(1,"case count");
        $display("N30_FAIL mismatches=192 cases=64,64,0,64,0,0,0,0");
        $display("SYNC_REPLAY seeds=512 check_steps=32768");
        $finish;
    end
endmodule

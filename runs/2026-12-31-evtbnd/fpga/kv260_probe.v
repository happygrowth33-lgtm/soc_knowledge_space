// IP Integrator module references use a Verilog top in Vivado 2022.2.
`default_nettype none
module kv260_probe (
    input  wire        clk,
    input  wire        reset,
    input  wire [31:0] control,
    output wire [31:0] status
);
    probe impl (.clk(clk), .reset(reset), .control(control), .status(status));
endmodule
`default_nettype wire

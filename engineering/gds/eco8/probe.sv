// Four register primitives and independent full-width reference registers.
// Four-state checks start after the first unconditional load.
`default_nettype none
module probe(input wire clk, input wire reset, input wire [31:0] control, output wire [31:0] status);
    logic [6:0] step;
    logic [15:0] state;
    logic [14:0] signature;
    logic done;
    logic [3:0] fault;
    wire clear = reset || control[17];
    wire start = step == 0;
    wire en_nq = start || state[0];
    wire en_xb = start || state[1];
    wire host = state[2];
    wire boot = start || state[3];
    wire en_dm = start || state[4];
    wire [1151:0] bus_a, bus_b;
    for (genvar i=0; i<72; i++) begin: words
        localparam logic [15:0] MASK = (i*197 + 2953);
        assign bus_a[16*i+:16] = state ^ MASK;
        assign bus_b[16*i+:16] = {state[6:0],state[15:7]} ^ ~MASK;
    end
    (* DONT_TOUCH = "yes" *) wire [1151:0] nq, ni;
    (* DONT_TOUCH = "yes" *) wire [513:0] xb;
    (* DONT_TOUCH = "yes" *) wire [511:0] dm;
    (* DONT_TOUCH = "yes" *) logic [1151:0] old_nq, old_ni;
    (* DONT_TOUCH = "yes" *) logic [513:0] old_xb;
    (* DONT_TOUCH = "yes" *) logic [511:0] old_dm;
    (* DONT_TOUCH = "yes" *) hbf_nq_capture u_nq(clk, en_nq, bus_a, nq);
    (* DONT_TOUCH = "yes" *) hbf_xbar_capture u_xb(clk, en_xb, bus_b[513:0], xb);
    (* DONT_TOUCH = "yes" *) hbf_ni_capture u_ni(clk, host || boot, bus_a, host, bus_b, ni);
    (* DONT_TOUCH = "yes" *) hbf_dm_capture u_dm(clk, en_dm, bus_a[1023:512], dm);
    always_ff @(posedge clk) begin
        if (en_nq) old_nq <= bus_a;
        if (en_xb) old_xb <= bus_b[513:0];
        if (host) old_ni <= bus_a;
        else if (boot) old_ni <= bus_b;
        if (en_dm) old_dm <= bus_a[1023:512];
    end
    wire [3:0] mismatch = {old_nq != nq, old_xb != xb, old_ni != ni, old_dm != dm};
    always_ff @(posedge clk) begin
        if (clear) begin
            state <= control[15:0] ^ 16'h1234;
            step <= 0;
            fault <= 0;
            signature <= 15'h354b;
            done <= 0;
        end else if (!done) begin
            if (!start) begin
                fault <= fault | mismatch;
                signature <= {signature[13:0],signature[14]} ^ nq[1151:1137] ^
                             xb[513:499] ^ ni[14:0] ^ dm[300:286];
            end
            state <= {state[14:0],state[15]^state[13]^state[12]^state[10]};
            if (step == 64) done <= 1;
            else step <= step + 1'b1;
        end
    end
    assign status = done ? {1'b1,5'b0,fault,step,signature} : 32'd0;
endmodule
`default_nettype wire

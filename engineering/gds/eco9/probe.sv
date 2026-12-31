// Compare the mask at full width. Independently count all six reset outputs.
`default_nettype none
module probe(input wire clk,input wire reset,input wire [31:0] control,output wire [31:0] status);
    wire clear=reset || control[17];
    logic [6:0] step;
    logic [23:0] key;
    logic [14:0] signature;
    logic [3:0] fault;
    logic done;
    logic pulse_n;
    logic [3:0] age;
    wire rst_n=pulse_n && !clear;
    (* DONT_TOUCH="yes" *) wire [5:0] regions;
    (* DONT_TOUCH="yes" *) wire [511:0] mask, golden;
    (* DONT_TOUCH="yes" *) hbf_rd_reset #(.RST_D(4)) u_regions(.clk,.rst_n,.regions);
    (* DONT_TOUCH="yes" *) hbf_rd_mask u_mask(.pg(key[23:14]),.plane(key[13:6]),.beat(key[5:0]),.pat(mask));
    (* DONT_TOUCH="yes" *) hbf_scr u_ref(.pg(key[23:14]),.plane(key[13:6]),.beat(key[5:0]),.pat(golden));
    logic [511:0] mask_q, golden_q;
    always_ff @(posedge clk) begin
        mask_q <= mask;
        golden_q <= golden;
    end
    wire [14:0] fold;
    for (genvar j=0;j<15;j++) begin : projection
        logic value;
        always_comb begin
            value=0;
            for (int i=j;i<512;i+=15) value=value^mask_q[i];
        end
        assign fold[j]=value;
    end
    always_ff @(posedge clk) begin
        if (clear) begin
            age<=0;
            pulse_n<=0;
            step<=0;
            key<={control[15:0],control[15:8] ^ 8'had};
            fault<=0;
            done<=0;
            signature<=15'h15f2;
        end else if (!done) begin
            pulse_n <= step[3:0]!=4'd14;
            if (!pulse_n || step[3:0]==4'd14) age<=0;
            else if (age<4) age<=age+1'b1;
            key<={key[22:0],key[23]^key[22]^key[21]^key[16]};
            if (step!=0) begin
                fault<=fault | {mask_q!=golden_q,regions!={6{age==4}},
                               (regions!=0 && regions!=6'h3f),(!pulse_n && regions!=0)};
                signature<={signature[13:0],signature[14]} ^ fold ^ {9'd0,regions};
            end
            if (step==64) done<=1;
            else step<=step+1'b1;
        end
    end
    assign status=done ? {1'b1,5'b0,fault,step,signature} : 0;
endmodule
`default_nettype wire

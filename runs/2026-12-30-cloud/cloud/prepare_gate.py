"""Recheck a routed hbf_rd_dir against measured XSim responses. No SDF delays."""
from pathlib import Path
import argparse
import re
import subprocess
import tempfile
import shutil

def sequential(lib):
    """Check Liberty before using a functional model for each drive strength."""
    text=lib.read_text()
    for name in ("DFFHQNx1_ASAP7_75t_R","DFFHQNx2_ASAP7_75t_R",
                 "DFFHQNx3_ASAP7_75t_R","DFFASRHQNx1_ASAP7_75t_R"):
        cell=text.split("cell ("+name+") {",1)[1].split("\n  }",1)[0]
        ff=cell.split("ff (IQN,IQNN) {",1)[1].split("}",1)[0]
        expect=['clocked_on : "CLK"', 'next_state : "!D"']
        if name.startswith("DFFASR"):
            expect.extend(['clear : "!SETN"', 'preset : "!RESETN"', 'clear_preset_var1 : L'])
        if not all(x in ff for x in expect) or 'function : "IQN"' not in cell:
            raise ValueError(f"Unknown Liberty behavior for {name}")
    # In the generated Yosys 0.64 model RESETN & ~SETN would force QN high
    # in normal operation. Use the Liberty clear, preset and next state directly.
    return """
module DFFHQNx1_ASAP7_75t_R(input CLK, D, output reg QN);
    always @(posedge CLK) QN <= ~D;
endmodule
module DFFHQNx2_ASAP7_75t_R(input CLK, D, output reg QN);
    always @(posedge CLK) QN <= ~D;
endmodule
module DFFHQNx3_ASAP7_75t_R(input CLK, D, output reg QN);
    always @(posedge CLK) QN <= ~D;
endmodule
module DFFASRHQNx1_ASAP7_75t_R(input CLK, D, RESETN, SETN, output reg QN);
    always @(posedge CLK or negedge SETN or negedge RESETN)
        if (!SETN) QN <= 0;
        else if (!RESETN) QN <= 1;
        else QN <= ~D;
endmodule
"""

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output",type=Path)
    ap.add_argument("lib",type=Path,help="Directory of uncompressed ASAP7 SS RVT liberty files")
    ap.add_argument("xsim",type=Path)
    args=ap.parse_args()
    expected=re.findall(r"^DIR_CASE seed=([0-9a-f]+) status=([0-9a-f]+)$",args.xsim.read_text(),re.M)
    if len(expected)!=64 or len(set(s for s,v in expected))!=64:
        raise ValueError("Expected 64 distinct XSim vectors")
    libs=sorted(args.lib.resolve().glob("*_RVT_SS_*.lib"))
    if len(libs)!=5:
        raise ValueError("Expected five ASAP7 SS Liberty files")
    # Yosys extracts Boolean cell behavior. Unresolved instances fail Icarus elaboration.
    with tempfile.TemporaryDirectory() as work:
        path=Path(work)
        (path/"models.ys").write_text("".join(
            f'read_liberty -ignore_miss_func -ignore_miss_dir -ignore_miss_data_latch "{f}"\n'
            for f in libs if "_SEQ_" not in f.name)+"write_verilog -noattr cells.v\n")
        (path/"ff.v").write_text(sequential(next(f for f in libs if "_SEQ_" in f.name)))
        subprocess.run(["yosys","-q","-s","models.ys"],check=True,cwd=path)
        source=Path(__file__).with_name("probe.sv").read_text()
        probe,count=re.subn(r'hbf_rd_dir #\([^\n]+\) dir \(', 'hbf_rd_dir dir (',source)
        if count!=1:
            raise ValueError("Cannot replace the directory parameter list")
        (path/"probe.sv").write_text(probe)
        (path/"vectors.hex").write_text("".join(seed+word+"\n" for seed,word in expected))
        (path/"gate_tb.sv").write_text("""`timescale 1ns/1ps
module gate_tb;
    reg clk=0, reset=1;
    reg [31:0] control=0;
    wire [31:0] status;
    reg [47:0] vectors [0:63];
    integer i, elapsed, total;
    always #5 clk = ~clk;
    probe p(.clk(clk),.control(control),.status(status),.reset(reset));
    initial begin
        $readmemh("vectors.hex",vectors);
        total = 0;
        repeat (5) @(negedge clk);
        for (i=0;i<64;i=i+1) begin
            #1;
            reset=0;
            control={16'h0002,vectors[i][47:32]};
            repeat (4) @(negedge clk);
            if (status !== 0) $fatal(1,"reset failed %x",status);
            #1 control[17]=0;
            elapsed=0;
            while (status[31] !== 1 && elapsed<8500) begin
                @(negedge clk);
                elapsed=elapsed+1;
            end
            if (status !== vectors[i][31:0] || elapsed!=={17'd0,status[14:0]})
                $fatal(1,"seed %h expected %h got %h at %0d",control[15:0],vectors[i][31:0],status,elapsed);
            total=total+elapsed;
            $display("DIR_CASE seed=%04x status=%08x",control[15:0],status);
        end
        $display("GATE_PASS seeds=64 completions=4096 cycles=%0d",total);
        $finish;
    end
endmodule
""")
        args.output.mkdir(exist_ok=True)
        for f in ("cells.v","ff.v","probe.sv","gate_tb.sv"):
            shutil.copy2(path/f,args.output/f)

if __name__=="__main__":
    main()

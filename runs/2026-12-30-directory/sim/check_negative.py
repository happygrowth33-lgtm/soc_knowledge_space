"""Turn off queue priority in a temporary copy. Fail unless the comparator detects it."""
from pathlib import Path
import subprocess, tempfile, sys, shutil
stage = Path(sys.argv[1]).resolve()
names = ["hbf_pkg.sv","hbf_fifo.sv","hbf_rr.sv","hbf_rd_plane.sv","hbf_rd_dir.sv",
         "hbf_rd_dir_reference.sv","probe.sv","compare_tb.sv"]
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    for name in names:
        shutil.copyfile(stage/name,d/name)
    target = d/"hbf_rd_dir.sv"
    source = target.read_text()
    assert source.count("xf_sel[b] <= xq_v ?") == 1
    target.write_text(source.replace("xf_sel[b] <= xq_v ?", "xf_sel[b] <= 1'b0 ?"))
    subprocess.run(["verilator","--binary","--timing","-DSYNTHESIS","--timescale","1ns/1ps",
                    "-CFLAGS","-std=c++20","-j","4","--top-module","compare_tb",*names],
                   check=True,cwd=d,stdout=subprocess.DEVNULL)
    r = subprocess.run(["obj_dir/Vcompare_tb"],cwd=d,stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT,text=True,timeout=60)
    print(r.stdout.strip())
    if r.returncode==0 or "XF diverged" not in r.stdout or "DIR_PASS" in r.stdout:
        raise SystemExit("The comparison did not reject the missing FIFO priority as expected")
    print("NEGATIVE_CONTROL_PASS queue priority error detected")

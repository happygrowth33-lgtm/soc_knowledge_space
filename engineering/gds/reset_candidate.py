"""Build a separate synchronous reset experiment. Leave all original source files intact."""
from pathlib import Path
import json, hashlib, shutil, difflib
src=Path(__file__).resolve().parent/'new/probe'
d=src.parent/'reset'
d.mkdir(exist_ok=True)
(d/'src').mkdir(exist_ok=True)
if not (d/'lib').exists():(d/'lib').symlink_to('../../flow/lib')
shutil.copy(src/'synth.ys',d/'synth.ys')
changes={
 'probe.sv':[('            prng <= seed',"""            {req_q, req_qq, kr_b, fe_b, g1_b, g2_b} <= '0;
            prng <= seed""")],
 'hbf_rd_plane.sv':[('        if (fresh) begin\n            row[e_old]',"""        if (!rst_n) begin
            {row, lvl, bad, dead, sent, over, err} <= '0;
        end else begin
        if (fresh) begin
            row[e_old]"""),("        if (dd_valid) dead[dd_e] <= 1'b1;", "        if (dd_valid) dead[dd_e] <= 1'b1;\n        end")],
 'hbf_rd_dir.sv':[
 ('        if (ask && !w_v[l2_port]) w_x',"""        if (!rst_n) w_x <= '0;
        else if (ask && !w_v[l2_port]) w_x"""),
 ('        if (ck_ld) ck_b',"""        if (!rst_n) {ck_b, sn_b, xf_b} <= '0;
        else begin
        if (ck_ld) ck_b"""),
 ('xf_e[xf_p]};\n    end','xf_e[xf_p]};\n        end\n    end'),
 ('            if (ck_ld) ck_sel[b]',"""            if (!rst_n) {ck_sel[b], sn_sel[b], xf_sel[b]} <= '0;
            else begin
            if (ck_ld) ck_sel[b]"""),
 ("xf_e[P] == 1'(b);\n        end","xf_e[P] == 1'(b);\n            end\n        end")],
 'hbf_fifo.sv':[("    always_ff @(posedge clk) if (i_valid && i_ready) mem[wp[LG-1:0]] <= i_data;", """    always_ff @(posedge clk) begin
        if (!rst_n) begin
            for (int i = 0; i < (1 << LG); i++) mem[i] <= '0;
        end else if (i_valid && i_ready) mem[wp[LG-1:0]] <= i_data;
    end""")]}
index=json.loads((src/'rtl.json').read_text())
patch=[]
for path,h in index.items():
    f=Path(path).name
    source=src/'src'/f
    assert hashlib.sha256(source.read_bytes()).hexdigest()==h
    old=s=source.read_text()
    for a,b in changes.get(f,[]):
        assert s.count(a)==1,(f,a)
        s=s.replace(a,b)
    (d/'src'/f).write_text(s)
    index[path]=hashlib.sha256(s.encode()).hexdigest()
    patch+=list(difflib.unified_diff(old.splitlines(True),s.splitlines(True),'a/'+path,'b/'+path))
(d/'rtl.json').write_text(json.dumps(index,indent=2)+'\n')
(d/'reset.patch').write_text(''.join(patch))

"""Eliminate only unused, undefined internal bit assignments, keeping all loads unchanged."""
from pathlib import Path
import re,shutil
p=Path(__file__).resolve().parent/'new'
f=p/'write'
o=p/'writefix'
o.mkdir(exist_ok=True)
s=(f/'mapped.v').read_text()
for bit in ['fu_ni','fr_ni','rep_ni','kill_ni']:
    uses=[l.strip() for l in s.splitlines() if re.search(r'\b'+bit+r'\b',l)]
    assert all(re.search(rf'^wire \[5:0\] {bit};$',l) or re.search(rf'\b{bit}\[[0-5]\]',l) for l in uses),uses
    line=f"  assign {bit}[5] = 1'bx;\n"
    assert s.count(line)==1 and s.count(bit+'[5]')==1 and not re.search(r'\b(input|output).*\b'+bit+r'\b',s)
    s=s.replace(line,'')
    s=s.replace(f'wire [5:0] {bit};',f'wire [4:0] {bit};')
(o/'mapped.v').write_text(s)
for i in ['synth.log','rtl.json','synth.ys']:shutil.copy(f/i,o/i)
print('Four unused internal X assignments removed. No driven loads changed.')

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp, re,hashlib,json,sys

source=Path('s3/compare')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare(k):
    d=Path('s3/gates')/k
    d.mkdir(exist_ok=True,parents=True)
    p=Path('stage/runs')/k/'ss/routed.v'
    logic,count=re.subn(r'^[ \t]*(?:FILLER\w*|TAPCELL\w*)\s+\S+\s*\(\s*\);','',p.read_text(),flags=re.M)
    (d/'logic.v').write_text(logic)
for key in sys.argv[1:]:prepare(key)

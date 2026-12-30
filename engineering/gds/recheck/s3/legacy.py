import tarfile, json,hashlib
from pathlib import Path
cat=json.loads(Path('../v10/archive.json').read_text())
for r in cat:
    if not r['label'].startswith('route-'):continue
    src=Path('../v10/objects')/(r['sha256']+'.tar.gz')
    paths={n:h for n,_,h in r['members']}
    with tarfile.open(src) as z:
        for name in ('ss/routed.odb','ss/routed.spef','fixed.tcl'):
            data=z.extractfile(name).read()
            assert hashlib.sha256(data).hexdigest()==paths[name]
            f=Path('s3/legacy')/r['label']/name
            f.parent.mkdir(exist_ok=True,parents=True)
            f.write_bytes(data)
    print(r['label'],flush=True)

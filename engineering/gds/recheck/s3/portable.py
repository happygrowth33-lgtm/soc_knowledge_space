"""Use continuously driven encoder outputs and a named FIFO input bus."""
from pathlib import Path
import hashlib,shutil,difflib,json,subprocess,concurrent.futures

def make(key):
    base='bank' if key=='direct' else 'pick'
    ref='reset' if key=='direct' else 'read_q'
    parent=Path('stage/new')
    path=parent/key
    path.mkdir()
    shutil.copytree(parent/base/'src',path/'src')
    shutil.copy(parent/base/'synth.ys',path/'synth.ys')
    (path/'lib').symlink_to('../../flow/lib')
    f=path/'src/hbf_rd_dir.sv'
    t=f.read_text()
    t=t.replace('output logic [$clog2(N)-1:0] idx','output wire [$clog2(N)-1:0] idx')
    i=t.index('    always_comb begin\n        idx =')
    t=t[:i]+"""    for (genvar j=0; j<LG; j++) begin : encode
        wire [N-1:0] term;
        for (genvar i=0; i<N; i++)
            assign term[i] = ((i >> j) & 1) != 0 && pick[i];
        assign idx[j] = |term;
    end
"""+t[t.index('endmodule',i):]
    t=t.replace('    hbf_fifo #','''    wire [LP_LG:0] xf_grant;
    assign xf_grant[LP_LG:1] = xf_p;
    assign xf_grant[0] = |(xf_e & xf_pick);
    hbf_fifo #''')
    t=t.replace('{xf_p, |(xf_e & xf_pick)}','xf_grant')
    f.write_text(t)
    old=(parent/ref/'src'/f.name).read_text()
    (path/'candidate.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),t.splitlines(True),'a/'+f.name,'b/'+f.name)))
    data=json.loads((parent/base/'rtl.json').read_text())
    data['rtl/hbf/hbf_rd_dir.sv']=hashlib.sha256(f.read_bytes()).hexdigest()
    (path/'rtl.json').write_text(json.dumps(data,indent=2)+'\n')
    print(key,'source ready',flush=True)
    with (path/'synth.log').open('w') as out:
        subprocess.run(['yosys','-Q','-m',str(Path.home()/'.local/src/yosys-slang/build/slang.so'),'-s','synth.ys'],cwd=path,stdout=out,stderr=subprocess.STDOUT,check=True)
    print(key,hashlib.sha256((path/'mapped.v').read_bytes()).hexdigest(),flush=True)

with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(make,['direct','select']))

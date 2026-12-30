"""Record an immutable build manifest using a local working RTL tree or a commit."""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
from .archive import name_check,digest
from .capture import git,sha
from .history import ENG,rtl_identity,build_identity,canonical,require

def outline(repo,rev,paths,working=False):
    commit=git(repo,'rev-parse','--verify',rev+'^{commit}').decode().strip()
    result={}
    for path in paths:
        name_check(path)
        require(path.startswith('rtl/') and PurePosixPath(path).suffix in ('.sv','.v','.vh','.svh','.vhd','.vhdl'),
                'Use explicit RTL paths, including headers')
        if working:
            p=(repo/path).resolve()
            require(p.is_relative_to(repo.resolve()),'External path')
            result[path]=digest(p).hexdigest()
        else:
            result[path]=sha(git(repo,'show',commit+':'+path))
    require(result,'Empty file list')
    return commit,result

def validate(r):
    require(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}',r['id']),'Invalid record ID')
    require(re.fullmatch('[0-9a-f]{40}',r['base']),'Expected full revision')
    require(r['files'] and r['requirements'] and r['block'],'Missing scope')
    for name in r['files']:
        require(name_check(name).startswith('rtl/'),'Only RTL paths are allowed')
    require(isinstance(r['config'],dict) and all(r['config'].get(k) for k in
        ['tool','target','parameters','constraints_sha256']),'A build needs a tool, target, parameters and SDC fingerprint')
    require(re.fullmatch('[0-9a-f]{64}',r['config']['constraints_sha256']),'Invalid constraint hash')
    require(re.fullmatch('[0-9a-f]{64}',r['artifact_sha256']),'Artifact fingerprint missing')
    require(r['stage'] in ('synthesis','placement','cts','global route','routed','FPGA','simulation','power'),'Invalid stage')
    require(r['origin'] in ('commit','working'),'Invalid origin')
    name_check(r['member'])
    name_check(r['archive'])
    return rtl_identity(r['files'],r['block']+' input set',r['base'])

def publish(r,folder):
    validate(r)
    folder.mkdir(exist_ok=True,parents=True)
    f=folder/(r['id']+'.json')
    text=json.dumps(r,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
    if f.exists():
        require(f.read_text()==text,'Record exists with different inputs. Use a new ID.')
    else:
        with f.open('x') as out:
            out.write(text)
    return f

def register(db,add,current):
    for path in sorted((ENG/'records/builds').glob('*.json')):
        r=json.loads(path.read_text())
        uid,tree=validate(r)
        require(path.stem==r['id'],'File and ID must match')
        row=db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',
                       (r['archive'],r['member'])).fetchone()
        require(row and row[0]==r['artifact_sha256'],'Artifact must match archived bytes')
        if not db.execute('SELECT 1 FROM rtl_version WHERE id=?',(uid,)).fetchone():
            add('rtl_version',uid,r['block']+' '+uid[4:14],r['origin'],r['base'],r['block']+' input set',tree,
                'Versioned manifest. Review working changes separately from the base commit.')
            for f,h in sorted(r['files'].items()):
                add('rtl_file',uid,f,h)
        for req in sorted(set(r['requirements'])):
            db.execute('INSERT OR IGNORE INTO rtl_requirement VALUES(?,?,?)',(uid,req,'declared scope'))

        add('eng_build',r['id'],r['block'],r['stage'],r['id'],None,'archived output',r['artifact_sha256'])
        for req in sorted(set(r['requirements'])):
            add('eng_build_scope',r['id'],req)
        fingerprint=build_identity(uid,r['block'],r['stage'],r['config'],r['artifact_sha256'])
        state='matches listed inputs' if all(current.get(f)==h for f,h in r['files'].items()) else 'different'
        add('rtl_build',r['id'],uid,fingerprint,canonical(r['config']),state)
        add('eng_storage_link',r['id'],r['archive'],'originals')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('design',type=Path)
    cli.add_argument('recipe',type=Path,help='Build descriptor with rtl_paths, config, block, inputs and artifact reference')
    cli.add_argument('--rev',default='HEAD')
    cli.add_argument('--working',action='store_true',help='Include actual local RTL bytes including uncommitted edits')
    cli.add_argument('--out',type=Path,default=ENG/'records/builds')
    a=cli.parse_args()
    descriptor=json.loads(a.recipe.read_text())
    commit,files=outline(a.design,a.rev,descriptor.pop('rtl_paths'),a.working)
    descriptor.update(base=commit,files=files,origin='working' if a.working else 'commit')
    path=publish(descriptor,a.out)
    print(path,validate(descriptor)[0])

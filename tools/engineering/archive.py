"""Compress original run files without copying credentials, absolute paths or symlinks.
Use a dedicated clean results directory. Keep storage location and credentials outside Git.
"""
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

SUFFIXES = {'.def','.odb','.spef','.v','.sv','.sdc','.rpt','.log','.jsonl','.sha256',
            '.tcl','.out','.rc','.utc','.dat','.xml','.txt','.csv','.bin','.dcp','.dtbo',
            '.gds','.json','.hex','.guide','.patch','.ys','.py','.sh','.cpp','.lyrdb'}
CHUNK = 1024*1024

def digest(p, factory=hashlib.sha256):
    h=factory()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(CHUNK),b''):
            h.update(block)
    return h

def name_check(s):
    if (not re.fullmatch(r'[A-Za-z0-9_.+-]+(?:/[A-Za-z0-9_.+-]+)*',s)
            or any(x in ('.','..') for x in s.split('/'))):
        raise ValueError('Unsafe relative artifact name')
    return s

def pack(files, output, label):
    name_check(label)
    output=Path(output)
    output.mkdir(exist_ok=True,parents=True)
    items=[]
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        archive=Path(tmp)/'part'
        with archive.open('wb') as handle, gzip.GzipFile(filename='', mode='wb', compresslevel=5,mtime=0,fileobj=handle) as zipped:
            with tarfile.open(mode='w|',fileobj=zipped) as tar:
                for rel,p in sorted(files.items()):
                    name_check(rel)
                    if (p.is_symlink() or not p.is_file() or
                        (p.suffix not in SUFFIXES and p.name not in ('SHA256SUMS','MANIFEST','deck.lyrdb.gz','LICENSE.ASAP7'))):
                        raise ValueError('Unsupported or linked artifact '+rel)
                    info=tarfile.TarInfo(rel)
                    info.size=p.stat().st_size
                    info.mode=0o600
                    with p.open('rb') as f:
                        tar.addfile(info,f)
                    items.append([rel,info.size,digest(p).hexdigest()])
        if not items:
            raise ValueError('No eligible run files')
        sha=digest(archive).hexdigest()
        target=output/(sha+'.tar.gz')
        if target.exists():
            if digest(target).hexdigest()!=sha:
                raise ValueError('Corrupt local object')
        else:
            archive.rename(target)
        rec={'label':label,'sha256':sha,'bytes':target.stat().st_size,'members':items,
             'key':'v10/sha256/'+target.name}
        validate(target,rec)
        return rec

def validate(p,rec,member=None,dest=None):
    if not re.fullmatch('[a-f0-9]{64}',rec['sha256']) or rec['key']!='v10/sha256/'+rec['sha256']+'.tar.gz':
        raise ValueError('Invalid object key')
    if p.stat().st_size!=rec['bytes'] or digest(p).hexdigest()!=rec['sha256']:
        raise ValueError('Archive digest mismatch')
    todo={name_check(n):(size,h) for n,size,h in rec['members']}
    if len(todo)!=len(rec['members']) or (member is not None and member not in todo):
        raise ValueError('Unknown or duplicate member')
    with tarfile.open(p,'r|gz') as tar:
        for info in tar:
            if not info.isfile() or info.name not in todo:
                raise ValueError('Unexpected archive member')
            size,sha=todo.pop(info.name)
            if info.size!=size:
                raise ValueError('Member size mismatch')
            sink=None
            if member==info.name and dest:
                sink=dest.open('xb')
            h=hashlib.sha256()
            try:
                with tar.extractfile(info) as src:
                    for data in iter(lambda:src.read(CHUNK),b''):
                        h.update(data)
                        if sink: sink.write(data)
            finally:
                if sink: sink.close()
            if h.hexdigest()!=sha:
                raise ValueError('Member hash mismatch')
    if todo: raise ValueError('Missing members')

def gcs(*args):
    return subprocess.check_output(['gcloud','storage',*args],text=True,timeout=3600)

def address(bucket,rec):
    if not re.fullmatch(r'gs://[a-z0-9][a-z0-9.-]{1,60}[a-z0-9]',bucket):
        raise ValueError('Use a bucket root')
    if rec['key']!='v10/sha256/'+rec['sha256']+'.tar.gz' or not re.fullmatch('[a-f0-9]{64}',rec['sha256']):
        raise ValueError('Invalid digest')
    return bucket+'/'+rec['key']

def check_bucket(bucket):
    if not re.fullmatch(r'gs://[a-z0-9][a-z0-9.-]{1,60}[a-z0-9]',bucket): raise ValueError('Bad bucket')
    b=json.loads(gcs('buckets','describe',bucket,'--format=json'))
    if b.get('public_access_prevention')!='enforced' or b.get('uniform_bucket_level_access') is not True:
        raise ValueError('Require uniform access and public access prevention')

def receipt(bucket,p,rec):
    uri=address(bucket,rec)
    obj=json.loads(gcs('objects','describe',uri,'--format=json'))
    # Server metadata and locally computed checksum must agree, including on skipped uploads.
    expected=base64.b64encode(digest(p,hashlib.md5).digest()).decode()
    generation=str(int(obj['generation']))
    if int(obj['size'])!=rec['bytes']:
        raise ValueError('Remote object verification failed')
    advertised=obj.get('md5_hash',obj.get('md5Hash'))
    if advertised==expected:
        return {**rec,'generation':generation,'md5':expected}
    # A composite GCS object has no server MD5. Verify the entire pinned generation.
    if advertised is not None or int(obj.get('component_count',0))<2:
        raise ValueError('Remote object verification failed')
    with tempfile.TemporaryDirectory() as root:
        saved=Path(root)/'original.tar.gz'
        gcs('cp',uri+'#'+generation,str(saved))
        validate(saved,rec)
        if base64.b64encode(digest(saved,hashlib.md5).digest()).decode()!=expected:
            raise ValueError('Remote object verification failed')
    return {**rec,'generation':generation,'md5':expected,'verification':'generation download and SHA-256'}

def publish(bucket,folder,rec):
    check_bucket(bucket)
    p=folder/Path(rec['key']).name
    validate(p,rec)
    try:
        gcs('cp','--if-generation-match=0',str(p),address(bucket,rec))
    except subprocess.CalledProcessError:
        # A retry can encounter a pre-existing object. Accept only identical server bytes.
        return receipt(bucket,p,rec)
    return receipt(bucket,p,rec)

def restore(rec,member,output,bucket=None,cache=None):
    if output.exists(): raise FileExistsError(output)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        extracted=Path(tmp)/'verified'
        if bucket:
            uri=address(bucket,rec)+'#'+str(int(rec['generation']))
            p=Path(tmp)/'download'
            gcs('cp',uri,str(p))
        elif cache:
            p=cache/Path(rec['key']).name
        else: raise ValueError('Supply cache or bucket')
        validate(p,rec,member,extracted)
        with output.open('xb') as dst,extracted.open('rb') as src:
            shutil.copyfileobj(src,dst)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    sp=cli.add_subparsers(dest='cmd',required=True)
    put=sp.add_parser('pack')
    put.add_argument('label')
    put.add_argument('run',type=Path)
    put.add_argument('cache',type=Path)
    put.add_argument('--bucket')
    pull=sp.add_parser('restore')
    pull.add_argument('catalog',type=Path)
    pull.add_argument('label')
    pull.add_argument('member')
    pull.add_argument('output',type=Path)
    src=pull.add_mutually_exclusive_group(required=True)
    src.add_argument('--cache',type=Path)
    src.add_argument('--bucket')
    a=cli.parse_args()
    if a.cmd=='pack':
        files={p.relative_to(a.run).as_posix():p for p in a.run.rglob('*') if p.is_file()}
        rec=pack(files,a.cache,a.label)
        if a.bucket: rec=publish(a.bucket,a.cache,rec)
        print(json.dumps([rec],indent=1))
    else:
        matches=[x for x in json.loads(a.catalog.read_text()) if x['label']==a.label]
        if len(matches)!=1: raise ValueError('Expected one matching archive')
        restore(matches[0],a.member,a.output,a.bucket,a.cache)

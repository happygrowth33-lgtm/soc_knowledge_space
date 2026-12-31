"""Bounded, opt-in hardware and cloud replays of the pinned stress workload.
No credentials or host names are written into the portable receipt.
"""
import argparse
import datetime
import getpass
import hashlib
import io
import json
from pathlib import Path
import re
import shlex
import subprocess
import tarfile
import time

ROOT=Path(__file__).resolve().parents[2]
RUN=ROOT/'runs/2026-12-30-cloud'
GATE="""set -euo pipefail
iverilog -g2012 -s gate_tb -o sim cells.v ff.v routed.v probe.sv gate_tb.sv
for i in 0 1 2 3 4 5 6 7; do
  cp "v$i.hex" vectors.hex
  timeout 240 vvp ./sim
done
"""
TEMP="""set -eu
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
cd "$d"
tar xzf -
sha256sum -c inputs.sha256 >/dev/null
"""
def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def run(cmd,data=None,timeout=180):
    return subprocess.run(cmd,input=data,stdout=subprocess.PIPE,timeout=timeout,check=True).stdout

def reference(build=None):
    if build=='kv260-sense':
        return ROOT/'wiki/evidence/eco13/xsim.log'
    if build=='kv260-host':
        return ROOT/'wiki/evidence/eco12/xsim.log'
    if build=='kv260-sync':
        return ROOT/'wiki/evidence/eco11/xsim.log'
    if build=='kv260-retry':
        return ROOT/'wiki/evidence/eco10/xsim.log'
    if build=='kv260-region':
        return ROOT/'wiki/evidence/eco9/xsim.log'
    if build=='kv260-banks':
        return ROOT/'wiki/evidence/eco8/xsim.log'
    if build=='kv260-evtbnd':
        return ROOT/'runs/2026-12-31-evtbnd/xsim.log'
    if build in ('kv260-pick0','kv260-slice0'):
        return ROOT/'runs/2026-12-31-tile/xsim.log'
    if build in ('kv260-tileq','kv260-duoq','kv260-tagq','kv260-capq','kv260-sliceq'):
        return ROOT/'runs/2026-12-31-tileq/xsim.log'
    return RUN/'sim/xsim.log'

def expected(build=None):
    text=reference(build).read_text()
    words=re.findall(r'^DIR_CASE seed=(\w{4}) status=(\w{8})$',text,re.M)
    if len(words)!=512 or len(set(s for s,v in words))!=512:
        raise ValueError('Bad stress reference')
    return words

def rx_compare(raw,frames):
    """Match hardware observations plus the injected single-bit failures."""
    pattern=rb'^RX_PROBE mode=([01]) seed=([1-8]) word=([a-f0-9]{8})$'
    words=re.findall(pattern,frames,re.M)
    if len(words)!=16 or re.findall(pattern,raw,re.M)!=words:
        raise ValueError('RX response mismatch')
    for i,(mode,seed,word) in enumerate(words):
        if int(mode)!=i//8 or int(seed)!=i%8+1 or int(word,16)>>16!=0x8040+0x4000*(i//8):
            raise ValueError('Bad seed, cycle count, done bit or comparison flag')
        if i>=8 and int(word,16)^int(words[i-8][2],16)!=0x40000000:
            raise ValueError('Injected error changed the RX event counts')
    required=[b'RX_BOARD_PASS sequences=8 cycles=512 pins=2075 injected=8 detected=8',
              b'RESTORED k26-starter-kits.bit.bin operating',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED']
    if not all(mark in raw.splitlines() for mark in required):
        raise ValueError('Missing RX hardware or restoration evidence')
    return sha(frames)

def bank_compare(raw,build='kv260-banks'):
    prefix={'kv260-region':'REGION','kv260-retry':'RETRY','kv260-host':'RETRY','kv260-sense':'RETRY','kv260-banks':'BANK'}[build]
    counter='capture_steps' if prefix=='BANK' else 'check_steps'
    # The low bits encode a signature of observed register contents.
    reference_lines=reference(build).read_text().splitlines()
    lines=raw.decode().splitlines()
    cases=[line for line in lines if line.startswith(prefix+'_CASE')]
    if cases!=reference_lines or len(cases)!=512:
        raise ValueError('Missing, reordered or mismatched register signatures')
    vectors=[]
    for i,line in enumerate(cases):
        match=re.fullmatch(prefix+r'_CASE seed=([0-9a-f]{4}) status=([0-9a-f]{8})',line)
        if not match or int(match[1],16)!=(0x15a3+i*0x9e37)&0xffff or int(match[2],16)>>15!=0x10040:
            raise ValueError('Invalid seed, capture error or wrong step count')
        vectors.append(' '.join(match.groups())+'\n')
    required=[f'{prefix}_PASS seeds=512 {counter}=32768','RESTORED k26-starter-kits.bit.bin operating',
              'BOOT_UNCHANGED','PACKAGE_REMOVED']
    if not all(line in lines for line in required):
        raise ValueError('Incomplete register test or restoration')
    if build in ('kv260-host','kv260-sense'):
        # The host patch restores KV-016 signatures. The full directory uses its own vectors.
        package=ROOT/'engineering/records/board'/(build+'.sha256')
        image=[line.split()[0] for line in package.read_text().splitlines()
               if line.endswith('  kv260-hbf-probe.bit.bin')]
        if len(image)!=1 or not re.fullmatch('[0-9a-f]{64}',image[0]):
            raise ValueError('Missing or invalid FPGA image digest')
        if build=='kv260-host' and reference('kv260-retry').read_text().splitlines()!=cases:
            raise ValueError('Host-only image or required reference mismatch')
        identity='SENSE_IMAGE' if build=='kv260-sense' else 'HOST_IMAGE'
        markers=[identity+' sha256='+image[0],'BEFORE k26-starter-kits.bit.bin operating',
                 'LOADED kv260-hbf-probe.bit.bin operating',*cases,*required]
        prefixes=('HOST_','SENSE_','BEFORE','LOADED','SYNC_','N30_','RETRY_','RESTORED','BOOT_UNCHANGED','PACKAGE_REMOVED','FAIL')
        if [line for line in lines if line.startswith(prefixes)]!=markers:
            raise ValueError('Missing or inconsistent board evidence')
    return sha(''.join(vectors).encode())


def sync_evidence(raw):
    """Verify a reproduction of N30 failure and bind each seed to both traces."""
    baseline=reference('kv260-retry').read_text().splitlines()
    synced=reference('kv260-sync').read_text().splitlines()
    lines=raw.decode().splitlines()
    counts=[0]*8
    records=[]
    vectors=[]
    if len(baseline)!=512 or len(synced)!=512:
        raise ValueError('Missing N30 reference vectors')
    for i,(prior,observed) in enumerate(zip(baseline,synced)):
        seed=(0x15a3+i*0x9e37)&0xffff
        case=seed%8
        start=1+(seed//8)%4
        requested=start if case==7 else start+1
        required=0 if case in (0,1,3) else requested
        original=re.fullmatch(f'RETRY_CASE seed={seed:04x} status=([0-9a-f]{{8}})',prior)
        if not original or int(original[1],16)>>15!=0x10040:
            raise ValueError('Invalid KV-016 reference')
        # Only the last sense changes. Its level is XORed into the low bits,
        # and the on-chip checker sets fault bit 24 on a level mismatch.
        mismatch=required!=requested
        word=int(original[1],16) ^ required ^ requested ^ (int(mismatch)<<24)
        if observed!=f'SYNC_CASE seed={seed:04x} status={word:08x}':
            raise ValueError('Unexpected synchronized retry response')
        counts[case]+=mismatch
        vectors.append(f'{seed:04x} {word:08x}\n')
        row=dict(index=i,seed=f'{seed:04x}',case=case,required=original[1],
                 synchronized=f'{word:08x}',required_level=required,requested_level=requested,
                 senses=3+(case if case in (1,2) else 0),mismatch=mismatch,
                 required_sha256=sha((prior+'\n').encode()),synchronized_sha256=sha((observed+'\n').encode()))
        records.append(json.dumps(row,sort_keys=True)+'\n')
    markers=['BEFORE k26-starter-kits.bit.bin operating','LOADED kv260-hbf-probe.bit.bin operating',
             *synced,f'N30_FAIL mismatches={sum(counts)} cases='+','.join(map(str,counts)),
             'SYNC_REPLAY seeds=512 check_steps=32768','RESTORED k26-starter-kits.bit.bin operating',
             'BOOT_UNCHANGED','PACKAGE_REMOVED']
    prefixes=('BEFORE','LOADED','SYNC_','N30_','RETRY_','RESTORED','BOOT_UNCHANGED','PACKAGE_REMOVED','FAIL')
    if [line for line in lines if line.startswith(prefixes)]!=markers:
        raise ValueError('Missing, reordered or unexpected N30 board or restoration evidence')
    return sha(''.join(vectors).encode()),''.join(records).encode(),counts


def sync_compare(raw):
    return sync_evidence(raw)[0]


def compare(raw,board,build=None):
    if board and build=='kv260-sync':
        return sync_compare(raw)
    if board and build in ('kv260-banks','kv260-region','kv260-retry','kv260-host','kv260-sense'):
        return bank_compare(raw,build)
    if board and build=='kv260-evtbnd':
        return rx_compare(raw,reference(build).read_bytes())
    text=raw.decode()
    words=re.findall(r'^DIR_CASE seed=(\w{4}) status=(\w{8})$',text,re.M)
    if words!=expected(build):
        raise ValueError('Mismatch or missing vector')
    if board:
        cycles=sum(int(w,16)&0x7fff for _,w in words)
        required=[f'BOARD_PASS seeds=512 completions=32768 cycles={cycles}',
                  'RESTORED k26-starter-kits.bit.bin operating','BOOT_UNCHANGED','PACKAGE_REMOVED']
        if not all(m in text.splitlines() for m in required):
            raise ValueError('Missing hardware or restoration evidence')
    elif len(re.findall(r'^GATE_PASS seeds=64 completions=4096 cycles=\d+$',text,re.M))!=8:
        raise ValueError('Incomplete replay')
    return sha(('\n'.join(s+' '+w for s,w in words)+'\n').encode())

def payload(files):
    memory=io.BytesIO()
    sums=''.join(f'{sha(value)}  {name}\n' for name,value in sorted(files.items()))
    with tarfile.open(fileobj=memory,mode='w:gz') as tar:
        for n,data in {**files,'inputs.sha256':sums.encode()}.items():
            if not re.fullmatch(r'[a-zA-Z0-9_.-]+',n) or n in {'.','..'}:
                raise ValueError('Bad input name')
            info=tarfile.TarInfo(n)
            info.size=len(data)
            info.mode=0o600
            tar.addfile(info,io.BytesIO(data))
    return memory.getvalue()

def verified(folder,manifest):
    files={}
    for line in manifest.read_text().splitlines():
        digest,filename=line.split()
        name=Path(filename).name
        if name in files or not re.fullmatch(r'[a-zA-Z0-9_.-]+',name):
            raise ValueError('Invalid file list')
        data=(folder/name).read_bytes()
        if digest!=sha(data):
            raise ValueError('Unexpected input '+name)
        files[name]=data
    return files

def gate(a,r):
    if not re.fullmatch(r'[a-z_]+',a.route):
        raise ValueError('Invalid route')
    files=verified(a.inputs,RUN/f'asap7/{a.route}/gate-inputs.sha256')
    r.update(build='route-'+a.route,input_sha256=sha(files['routed.v']))
    words=expected()
    for i in range(8):
        files[f'v{i}.hex']=''.join(s+w+'\n' for s,w in words[i*64:i*64+64]).encode()
    data=payload(files)
    command=['gcloud','compute','instances']
    options=['--project='+a.project,'--zone='+a.zone,'--quiet']
    instance=a.target.split('@')[-1]
    def state():
        return run(command+['describe',instance,'--format=value(status)']+options).decode().strip()
    status=state()
    manage=status=='TERMINATED' and a.manage_vm
    if status!='RUNNING' and not manage:
        raise RuntimeError('Worker must be running or stopped with --manage-vm')
    if not manage:
        r['restored']='RUNNING (unchanged)'
    try:
        if manage:
            run(command+['start',instance]+options,timeout=420)
        ssh=['gcloud','compute','ssh',a.target,*options,'--ssh-flag=-T']
        for i in range(12):
            try:
                run(ssh+['--command=command -v iverilog && command -v vvp'],timeout=45)
                break
            except (subprocess.CalledProcessError,subprocess.TimeoutExpired):
                if i==11: raise
                time.sleep(5)
        return run(ssh+['--command=bash -c '+shlex.quote(TEMP+GATE)],data,timeout=2100)
    finally:
        if manage:
            run(command+['stop',instance]+options,timeout=500)
            if state()!='TERMINATED':
                raise RuntimeError('Worker still active')
            r['restored']='TERMINATED'

def kv260(a,r):
    # Pass only the explicitly supplied package. The reference lives in this checkout.
    build=getattr(a,'build','kv260-stress')
    if build not in ('kv260-stress','kv260-reset','kv260-direct','kv260-tile','kv260-tileq','kv260-duoq','kv260-tagq','kv260-evtbnd','kv260-capq','kv260-pick0','kv260-sliceq','kv260-slice0','kv260-banks','kv260-region','kv260-retry','kv260-sync','kv260-host','kv260-sense'):
        raise ValueError('Unknown KV260 build')
    m=RUN/'fpga/package.sha256' if build=='kv260-stress' else ROOT/'engineering/records/board'/(build+'.sha256')
    files=verified(a.inputs,m)
    files['SHA256SUMS']=m.read_bytes()
    r.update(build=build,input_sha256=sha(files['kv260-hbf-probe.bit.bin']))
    ssh=['ssh',*shlex.split(a.ssh_args),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',a.target]
    pre="""set -eu
grep -aq KV260 /proc/device-tree/model
test "$(tr -d '\\000' </proc/device-tree/fpga-full/firmware-name)" = k26-starter-kits.bit.bin
grep -qx operating /sys/class/fpga_manager/fpga0/state
test ! -e /lib/firmware/xilinx/kv260-hbf-probe
"""
    run(ssh+[pre])
    # Separate the package upload from authentication. Keep sudo input out of logs and arguments.
    remote=run(ssh+["set -eu; d=$(mktemp -d /tmp/ks10.XXXXXXXXXX); cd \"$d\"; tar xzf -; sha256sum -c inputs.sha256 >/dev/null; printf '%s' \"$d\""],payload(files)).decode()
    if not re.fullmatch('/tmp/ks10[.][a-zA-Z0-9]{10}',remote):
        raise RuntimeError('Unexpected staging path')
    try:
        run(ssh+['cd '+remote+' && cc -O2 -Wall test_probe.c -o test_probe && test -x ./test_probe'])
        pwd=(getpass.getpass('KV260 sudo: ')+'\n').encode() if a.prompt else None
        sudo="sudo -S -p ''" if a.prompt else 'sudo -n'
        identity={'kv260-host':'HOST_IMAGE','kv260-sense':'SENSE_IMAGE'}.get(build)
        image_check=("sha256sum kv260-hbf-probe.bit.bin | awk '{print \"" + identity + " sha256=\" $1}'"
                     if identity else '')
        command=pre+f"""
cd {remote}
boot_hash() {{ find /boot -type f -readable -exec sha256sum {{}} + | LC_ALL=C sort | sha256sum; }}
before=$(boot_hash)
{image_check}
{sudo} bash ./run_board_test.sh
test "$before" = "$(boot_hash)"
echo BOOT_UNCHANGED
test ! -e /lib/firmware/xilinx/kv260-hbf-probe
echo PACKAGE_REMOVED
"""
        raw=run(ssh+[command],pwd,timeout=300)
    finally:
        run(ssh+[pre+'rm -rf -- '+remote])
    r['restored']='k26-starter-kits.bit.bin operating'
    return raw

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('job',choices=['gate','kv260'])
    p.add_argument('inputs',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--target',required=True)
    p.add_argument('--route',default='local_both')
    p.add_argument('--build',choices=['kv260-stress','kv260-reset','kv260-direct','kv260-tile','kv260-tileq','kv260-duoq','kv260-tagq','kv260-evtbnd','kv260-capq','kv260-pick0','kv260-sliceq','kv260-slice0','kv260-banks','kv260-region','kv260-retry','kv260-sync','kv260-host','kv260-sense'],default='kv260-stress')
    p.add_argument('--project')
    p.add_argument('--zone')
    p.add_argument('--manage-vm',action='store_true')
    p.add_argument('--ssh-args',default='')
    p.add_argument('--prompt',action='store_true')
    a=p.parse_args()
    if a.job=='gate' and not (a.project and a.zone):
        p.error('Supply --project and --zone')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_@.-]*',a.target):
        p.error('Invalid target')
    a.out.mkdir()
    receipt={'job':a.job,'started':now(),'state':'running','reference_sha256':sha(reference(a.build if a.job=='kv260' else None).read_bytes())}
    def save():
        tmp=a.out/'state.tmp'
        tmp.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
        tmp.replace(a.out/'job.json')
    save()
    try:
        raw=gate(a,receipt) if a.job=='gate' else kv260(a,receipt)
        (a.out/'run.log').write_bytes(raw)
        sync=a.job=='kv260' and a.build=='kv260-sync'
        if sync:
            proof,records,counts=sync_evidence(raw)
            (a.out/'seeds.jsonl').write_bytes(records)
            receipt.update(design_state='failed',n30_failures=sum(counts),case_failures=counts,
                           seeds_sha256=sha(records),required_sha256=sha(reference('kv260-retry').read_bytes()))
        else:
            proof=compare(raw,a.job=='kv260',a.build if a.job=='kv260' else None)
        receipt.update(state='pass',vectors_sha256=proof,log_sha256=sha(raw))
        if a.job=='kv260' and a.build=='kv260-evtbnd':
            receipt.update(seeds=8,cycles=512,pins=2075,injected=8,detected=8)
        elif a.job=='kv260' and a.build in ('kv260-region','kv260-retry','kv260-sync','kv260-host','kv260-sense'):
            receipt.update(seeds=512,check_steps=32768)
        elif a.job=='kv260' and a.build=='kv260-banks':
            receipt.update(seeds=512,capture_steps=32768)
        else:
            receipt.update(seeds=512,reads=32768)
    except BaseException as error:
        receipt.update(state='failed',reason=type(error).__name__)
        raise
    finally:
        receipt['ended']=now()
        save()
    if sync:
        print('SYNC_REPLAY complete. N30_FAIL',receipt['n30_failures'],'of',receipt['seeds'])
    else:
        print('PASS',receipt['job'],receipt['seeds'],receipt.get('cycles',receipt.get('reads',receipt.get('capture_steps',receipt.get('check_steps')))))

if __name__=='__main__':
    main()

"""Tie an ASAP7 GDS, its independent checks and its corners to one exact routed DEF."""
import json
import re
from .history import ENG, require, sha

def corner(path):
    """Collect a completed OpenROAD corner. Never substitute zero for a missing report."""
    log=(path/'route.log').read_text()
    def extract(pattern):
        found=re.findall(pattern,log,re.M)
        require(len(found)==1,'Expected one '+pattern+' in '+str(path))
        return float(found[0])
    require('ROUTED 1' in log and '[ERROR ' not in log,'Incomplete route')
    grid=all('GRID '+rail+' OK 1' in log for rail in ('VDD','VSS'))
    drc=(path.parent/'ss/drc.rpt').read_text()
    errors=drc.count('violation type:')
    require(not drc.strip() or errors,'Unexpected DRC report')
    electrical=(path/'electrical.rpt').read_text()
    count=electrical.count('(VIOLATED)')
    require(not electrical.strip() or count,'Unexpected electrical report')
    return dict(setup_ps=extract(r'^worst slack max ([\d.-]+)$'),
                hold_ps=extract(r'^worst slack min ([\d.-]+)$'),
                electrical=count,drc=errors,grid_checked=int(grid))

def populate(db,add):
    for file in sorted((ENG/'records/streamout').glob('*.json')):
        row=json.loads(file.read_text())
        label=file.stem
        build=row['build']
        a=row['stream']
        links=row['connect']
        rules=row['deck']
        def member(name,archive=label):
            rec=db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',(archive,name)).fetchone()
            require(rec,'Missing archive member '+archive+'/'+name)
            return rec[0]
        def proof(name,obj,style=1):
            data=json.dumps(obj,indent=style)+('\n' if style==2 else '')
            require(member(name)==sha(data.encode()),'Archive proof mismatch '+name)
        proof('layout/stream.json',a,2)
        proof('layout/connect.json',links)
        proof('layout/deck.json',rules)
        route=db.execute('SELECT block,digest FROM eng_build WHERE id=?',(build,)).fetchone()
        require(route and route[0]==a['top']==links['top']==rules['top'] and route[1]==a['def_sha256'],
                'DEF identity mismatch '+build)
        name='layout/'+a['gds_file']
        require(a['status']=='pass' and a['unresolved']==a['empty']==0 and member(name)==a['gds_sha256']
                and a['components']==links['instances']==links['of_them_in_netlist'],'Inconsistent GDS '+label)
        require(links['clean']==(not links['faults']),'Inconsistent connectivity '+label)
        old=build.startswith('route-')
        if old:
            add('eng_storage_link',build,label,'GDS and physical checks')
        else:
            require(member('route/ss/routed.def')==route[1] and label==build,'Wrong route '+build)
            add('eng_layout',build,member('route/ss/routed.v'),member('route/ss/routed.spef'))
            for n in ('ss','ff'):
                for p in ('route.log','setup.rpt','hold.rpt','electrical.rpt','power.rpt'):
                    member('route/'+n+'/'+p)
            config=json.loads(db.execute('SELECT configuration FROM rtl_build WHERE build=?',(build,)).fetchone()[0])
            if 'routing_lef_sha256' in config:
                require(config['routing_lef_sha256']==member('route/routing.lef'),'Router LEF mismatch')
            if 'resume' in config:
                source=config['resume']
                require(source['grt_odb']==member('route/ss/grt.odb',source['build']),'ECO checkpoint mismatch')
            require(config['mapped_sha256']==member('synth/mapped.v') and
                    config['flow_sha256']==member('route/run.tcl'),'Implementation input mismatch')
            for src,h in db.execute('SELECT path,sha256 FROM rtl_file f JOIN rtl_build b USING(version) WHERE b.build=?',(build,)):
                require(h==member('synth/src/'+src.split('/')[-1]),'RTL input mismatch '+src)
            if 'probe_sha256' in config:
                require(config['probe_sha256']==member('synth/src/probe.sv'),'Wrong diagnostic shell')
        add('eng_storage_link',build,'gds-methods','Stream and check methods')
        replay=row.get('replay',{})
        result=replay.get('status','not run')
        if 'rx_replay' in row:
            replay=row['rx_replay']
            key=replay['key']
            target='gates/'+key+'/'
            ar='gds-rx-compare'
            evidence=ar
            if key in ('rx512-port','rx512-tune'):
                evidence='gds-p0-rx-gates'
                add('eng_storage_link',build,evidence,'RX gate replay')
                report=row['simulators']
                root='xsim/'+key+'/'
                require(member('xsim/proof.json',evidence)==sha((ENG.parent/'wiki/evidence/p0/rx-gates.json').read_bytes())
                        and report==json.loads((ENG.parent/'wiki/evidence/p0/rx-gates.json').read_text())[key]
                        and report['xsim']=='pass' and report['frames']==replay['frames']
                        and report['net']==replay['net_sha256'] and report['cycles']==32768
                        and report['inputs']['logic.v']==member(root+'logic.v',evidence),'Bad XSim proof')
                for i in range(1,9):
                    require(member(root+str(i)+'/run.log',evidence)==sha(b'GATE_RX_PASS cycles=4096 pins=2075\n'),
                            'Bad XSim gate log')
                require(report['icarus']=='incomplete' and report['icarus_return_code']==1
                        and report['verilator']=='pass' and member(root+'verilator.txt',evidence)
                        == member(root+'measured.txt',evidence)==sha(b'GATE_RX_PASS cycles=4096 pins=2075\n'*8),
                        'Incomplete RX gate cross-check')
                target=root
            elif config.get('campaign') in ('P0','ECO5'):
                target='replay/'
                evidence=label
            require(build=='gds-'+key and a['top']=='ucie_adapter_rx' and replay['status']=='pass'
                    and replay['cycles']==32768 and len(replay['frames'])==8
                    and replay['net_sha256']==member('route/ss/routed.v')
                    and sha((json.dumps(replay,indent=2)+'\n').encode())==member(target+'result.json',evidence),
                    'RX gate replay mismatch')
            for i,digest in enumerate(replay['frames'],1):
                require(digest==member('compare/frames_'+str(i)+'.hex',ar) and
                        member(target+str(i)+'/run.log',evidence)==sha(b'GATE_RX_PASS cycles=4096 pins=2075\n'),
                        'RX gate vector mismatch')
            result='pass'
            replay=dict(replay,seeds=8)
            add('eng_storage_link',build,ar,'RX cycle comparison and netlist simulation')
        elif result=='pass':
            proof('replay/result.json',replay,2)
            require(replay['net_sha256']==member('route/ss/routed.v') and
                    replay['reference_sha256']==(member('reference.hex') if config.get('campaign')=='ECO7' else member(row['run']['name'].split('-')[0]+'/reference.hex',
                        'gds-eco5-sim' if config.get('campaign')=='ECO5' else 'gds-p0-sim')
                        if config.get('campaign') in ('P0','ECO5') else member('stage/bench/reference.hex','gds-methods'))
                    and replay['seeds']==512 and replay['completions']==32768,'Replay identity mismatch')
            for i in range(8): member('replay/'+str(i)+'/run.log')
        elif result=='fail':
            member('replay/0/run.log')
        add('eng_gds',build,label,name,'existing DEF' if old else 'new route',a['top'],*a['bounds_um'][1],
            a['components'],a['fillers'],a['taps'],a['pins'],a['masters'],a['matched_labels'],sum(links['faults'].values()),
            rules['rules_checked'],rules['violations'],rules['wires'],result,replay.get('seeds',0),replay.get('cycles'))
        if old:
            db.execute("""INSERT INTO eng_gds_corner SELECT c.build,p.corner,p.period_ps,p.setup_ps,p.hold_ps,
                        p.drc,p.electrical,NULL FROM eng_corner c JOIN physical_trial p ON p.name=c.trial WHERE c.build=?""",(build,))
        else:
            require(set(row['corners'])=={'SS','FF'},'Expected SS and FF')
            for n,v in row['corners'].items():
                add('eng_gds_corner',build,n,config['period_ps'],v['setup_ps'],v['hold_ps'],v['drc'],v['electrical'],v['grid_checked'])
        require(db.execute('SELECT count(*) FROM eng_gds_corner WHERE build=?',(build,)).fetchone()[0]==2,
                'Both corners are required for '+build)


    rows=json.loads((ENG/'records/gds-sweep.json').read_text())
    extra=ENG/'records/gds-clock-check.json'

    def digest(a,p):
        x=db.execute("SELECT sha256 FROM eng_member WHERE archive=? AND path=?",(a,p)).fetchone()
        require(x,'Missing archived '+p)
        return x[0]
    board=(ENG/'records/jobs/KV-002/run.log').read_text()
    cases=re.findall(r'DIR_CASE seed=([\da-f]{4}) status=([\da-f]{8})',board)
    expected=''.join(seed+status+'\n' for seed,status in cases)
    require(len(set(k for k,v in cases))==512 and sha(expected.encode())==digest('gds-methods','stage/bench/reference.hex'),
            'KV-002 vector mismatch')
    require(digest('gds-sweep','sweep/summary.json')==sha((json.dumps(rows,indent=2)+'\n').encode()),
            'STA sweep report mismatch')
    if extra.is_file():
        more=json.loads(extra.read_text())
        require(digest('gds-clock','sweep/summary.json')==sha((json.dumps(more,indent=2)+'\n').encode()),
                'Follow-up STA report mismatch')
    else:
        more=[]
    latest=ENG/'records/pvt-clock.json'
    require(sha(latest.read_bytes())==digest('gds-pvt','sweep/summary.json'),'Aligned clock report mismatch')
    sources=[('gds-sweep',r) for r in rows]+[('gds-clock',r) for r in more]
    p0=ENG/'records/p0-clock.json'
    require(sha(p0.read_bytes())==digest('gds-p0-sta','sweep/summary.json'),'P0 sweep mismatch')
    sources.extend(('gds-p0-sta',r) for r in json.loads(p0.read_text()))
    eco=ENG/'records/eco5-clock.json'
    require(sha(eco.read_bytes())==digest('gds-eco5-sta','sweep/summary.json'),'ECO5 sweep mismatch')
    sources.extend(('gds-eco5-sta',r) for r in json.loads(eco.read_text()))
    directory=ENG/'records/eco7-clock.json'
    require(sha(directory.read_bytes())==digest('gds-eco7-sta','sweep/summary.json'),'Directory sweep mismatch')
    sources.extend(('gds-eco7-sta',r) for r in json.loads(directory.read_text()))
    for source,row in sources+[('gds-pvt',r) for r in json.loads(latest.read_text())]:
        c=row['corner']
        b='gds-'+row['key']
        p=row['period_ps']
        require(row['odb']==digest(b,'route/ss/routed.odb') and
                row['spef']==digest(b,'route/'+c.lower()+'/routed.spef'),'Wrong sweep input '+b)
        report=f"sweep/{row['key']}/{p}/{c.lower()}/route.log"
        add('eng_gds_sweep',b,c,p,row['setup_ps'],row['hold_ps'],row['electrical'],source,report)
        db.execute("INSERT OR IGNORE INTO eng_storage_link VALUES(?, ?,'Timing sensitivity')",(b,source))
    for b in ('gds-probe','gds-reset'):
        add('eng_storage_link',b,'gds-rtl','Verilator RTL replay')
    for b in ('gds-rx-125','gds-rx-139','gds-writefix','gds-writefix-128','gds-probe'):
        add('eng_storage_link',b,'gds-attempts','Earlier failures')
    for s in db.execute("""SELECT build,corner,period_ps,setup_ps,hold_ps,electrical FROM eng_gds_corner
                            WHERE build IN (SELECT build FROM eng_gds_sweep)"""):
        match=db.execute("SELECT setup_ps,hold_ps,electrical FROM eng_gds_sweep WHERE build=? AND corner=? AND period_ps=?",tuple(s[:3])).fetchone()
        require(match and tuple(match)==tuple(s[3:]),'Target STA replay mismatch '+s[0])

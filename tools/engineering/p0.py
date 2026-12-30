"""Validate the P0 routes, bounded replay evidence and independent hierarchy read."""
import json
import re
from .history import ENG, ROOT, load, require, sha
from . import runner

EVIDENCE = ROOT / 'wiki/evidence/p0'


def populate(db, add, member):
    def checked(file, archive, path):
        raw = (EVIDENCE / file).read_bytes()
        require(sha(raw) == member(archive, path), 'Wrong evidence ' + file)
        return json.loads(raw)

    sim = 'gds-p0-sim'
    proof = checked('rtlproof.json', sim, 'rtlproof.json')
    for folder in ('compare', 'compare2'):
        for report in ('measured.txt', 'verilator.txt'):
            require(member(sim, folder + '/' + report) == proof['rx']['sha256']
                    == member('gds-rx-compare', 'compare/measured.txt'), 'RX cycle mismatch')
        require(member(sim, folder + '/stimuli.sha256') == proof['rx']['stimuli']
                == member('gds-rx-compare', 'compare/stimuli.sha256'), 'RX stimulus mismatch')
        for i in range(1, 9):
            name = f'/stimulus_{i}.hex'
            require(member(sim, folder + name) == member('gds-rx-compare', 'compare' + name), 'Wrong RX input')

    for base in ('tile', 'tileq', 'tree', 'treeq'):
        r = proof[base]
        require(r['seeds'] == 512 and r['reads'] == 32768 and r['queue'] == int(base.endswith('q'))
                and len(r['logs']) == 8 and r['inputs'] == member(sim, base + '/xsim/inputs.sha256'),
                'Bad HBF test configuration')
        for i, digest in enumerate(r['logs']):
            require(digest == member(sim, f'{base}/xsim/x{i}.log') == member(sim, f'{base}/verilator/v{i}.log'),
                    'Simulator disagreement ' + base)
        board = 'kv260-tileq' if r['queue'] else 'kv260-tile'
        words = runner.expected(board)
        require(r['sha256'] == member(sim, base + '/reference.hex')
                == sha(''.join(s + w + '\n' for s,w in words).encode())
                and r['cycles'] == sum(int(w,16) & 0x7fff for _,w in words), 'Queue oracle mismatch')
    require(proof['tile']['sha256'] != proof['tileq']['sha256'], 'Shared queue reference')

    for build, settings in db.execute("""SELECT build,configuration FROM rtl_build
                                    WHERE json_extract(configuration,'$.campaign')='P0'"""):
        cfg = json.loads(settings)
        name = build.removeprefix('gds-')
        base, recipe = name.split('-')
        data = load('records/streamout/' + build + '.json')
        info = data['run']
        require(sha((json.dumps(info,indent=2)+'\n').encode()) == member(build, 'route/completed.json')
                and info['name']==name and info['top']==data['stream']['top'] and recipe==cfg['recipe']
                and info['period']==cfg['period_ps'] and info['hold_post']==cfg['hold_margin_ps']
                and info['hold_pre']==cfg['pre_hold_ps'] and cfg['libraries']==member('gds-pvt','library.json'),
                'Inconsistent physical run ' + build)
        sweeps = db.execute("""SELECT count(*),count(DISTINCT period_ps) FROM eng_gds_sweep
                               WHERE build=? AND archive='gds-p0-sta'""", (build,)).fetchone()
        require(tuple(sweeps)==(10,5), 'Missing P0 sensitivity data')
        board = {'tile':'KV-005','tileq':'KV-006'}.get(base)
        prior = cfg.get('rtl_parent',cfg.get('baseline'))
        mode = 'RTL' if 'rtl_parent' in cfg else 'physical'
        status = 'Same mapped netlist as parent'
        if mode == 'RTL':
            require(sha((ENG/'gds/p0'/(base+'.patch')).read_bytes()) == cfg['candidate_patch']
                    == member(build, 'synth/candidate.patch'), 'RTL diff mismatch')
            rx = base.startswith('rx')
            scope = base[2:]+'-bit CRC groups' if rx else ('Directory, NP_Q=LAT_Q=1' if base.endswith('q') else 'Probe, NP_Q=LAT_Q=0')
            status = board+' passed' if board else 'RTL matched'
            if not rx:
                r = data['replay']
                require(r['key']==name and r['cycles']==proof[base]['cycles']
                        and r['reference_sha256']==proof[base]['sha256'], 'Wrong HBF replay')
                for i in range(8):
                    require(member(build, f'replay/{i}/vectors.hex') ==
                            sha(''.join(k+w+'\n' for k,w in runner.expected('kv260-tileq' if base.endswith('q')
                            else 'kv260-tile')[64*i:64*(i+1)]).encode()), 'Wrong replay shard')
            else:
                require(cfg['crc_chunk_bits']==int(base[2:]), 'Wrong CRC width')
            replay = 'rx_replay' in data or 'replay' in data
            detail = 'Verilator and XSim agree. ' + ('Netlist replay passed.' if replay else 'This route has no gate replay.')
            if board=='KV-006':
                detail += ' The board wraps the same queued DUT.'
            add('eng_candidate',build,prior,status,scope,detail,'Timing and geometry review')
            add('eng_storage_link',build,sim,'RTL comparison')
        add('eng_p0_run',build,recipe,prior,mode,board,status,round(info['ended']-info['started'],3))
        add('eng_storage_link',build,'gds-pvt','Aligned Liberty files')
        require(len(data['paths'])==4,'Incomplete timing paths')
        for path in data['paths']:
            corner,mode=path['corner'],path['mode']
            prefix='route/'+corner.lower()+'/'
            report=prefix+mode+'.rpt'
            require(member(build,report)==path['report_sha256'] and member(build,prefix+'route.log')==path['log_sha256']
                    and path['slack_ps']==data['corners'][corner][mode+'_ps'], 'Different endpoint report')
            add('eng_p0_path',build,corner,mode,path['startpoint'],path['endpoint'],path['group'],
                path['slack_ps'],path['tns_ps'],report)
        for corner in ('SS','FF'):
            report = 'route/'+corner.lower()+'/power.rpt'
            raw = data['power_w'][corner]
            require(sha(raw.encode()) == member(build,report), 'Power report mismatch')
            line, = re.findall(r'^Total\s+(.*)$',raw,re.M)
            values = [float(n)*1000 for n in line.split()[:4]]
            require(all(v>=0 for v in values) and abs(sum(values[:3])-values[3])<0.01*values[3], 'Power units')
            add('eng_p0_power',build,corner,*values,report)

    label = 'gds-die-assembly'
    current = checked('resolved.json',label,'die/resolved.json')
    second = checked('independent.json',label,'die/independent.json')
    checks = {r['cell']:r for r in checked('interface.json',label,'interface.json')}
    top = current['top']
    old = db.execute('SELECT sha256 FROM eng_die WHERE top=?',(top,)).fetchone()
    require(old and old[0]==current['source'] and current['pin_check']==member(label,'interface.json')
            and current['prior_sha256']==member(label,'die/hbf_base_die_assembly.gds.gz')
            and second['status']=='pass' and second['unresolved']==0
            and all(second[f]==current[f] for f in ('top','file','sha256','channels','top_references','cells'))
            and current['sha256']==member(label,'die/'+current['file'])
            and second['outline']==[[-5487.5,-8000.0],[5487.5,8000.0]]
            and second['channel_children']==current['placements_per_channel']
            and second['pin_chain']==current['pin_chain_placements']==128
            and sum(second['channel_children'].values())*current['channels']==current['detailed_channel_placements']==288
            and len(current['ram_abstracts'])==second['ram_abstracts']==21 and current['open'],
            'Inconsistent HBF assembly')
    add('eng_die_assembly',top,label,'die/'+current['file'],current['sha256'],current['channels'],current['cells'],
        current['detailed_channel_placements'],second['pin_chain'],second['ram_abstracts'],second['unresolved'],
        second['reader'],'Engineering assembly',json.dumps(current['open']))
    for r in current['ram_abstracts']:
        path = 'input/ram/'+r['name']+'.lef'
        require(member(label,path)==r['lef'] and r['rectangles']>=r['pins']>0, 'Wrong SRAM abstract')
        add('eng_die_ram',top,r['name'],*r['size_um'],r['pins'],r['rectangles'],label,path)
    for m in current['macros']:
        cell = m['cell']
        r = checks.pop(cell)
        path = 'input/'+m['file']
        count = second['pin_chain'] if cell=='hbf_die_pins' else second['channel_children'][cell+'_detail']*second['channels']
        require(m['reopened'] and r['errors']==0 and m['signals']==m['pins_on_metal']==r['signals']
                and member(label,path)==m['sha256']==r['layout_sha256'] and count==m['placements']
                and member(label,'pins/'+cell+'.pins.json')==r['labels_sha256']
                and member(label,'input/'+r['spec'])==r['spec_sha256'], 'Macro evidence mismatch '+cell)
        if cell=='hbf_ecc_dec':
            xor=m['new_view_xor_dbu2']
            require(len(xor)==10 and not any(xor.values()) and m['signals']==1111 and count==64
                    and m['abstract_sha256']==member(label,'die/hbf_ecc_dec_M4_up.gds.gz'), 'ECC footprint mismatch')
        if cell=='hbf_die_pins':
            require(m['old_m5_uncovered_dbu2']==0 and m['old_m5']==5118, 'Pin chain mismatch')
        add('eng_die_component',top,cell,count,m['signals'],m['pins_on_metal'],r['windows'],r['errors'],label,path)
    require(not checks and len(current['macros'])==6, 'Incomplete interface review')

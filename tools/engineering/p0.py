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

    rx_board=load('records/builds/kv260-evtbnd.json')
    board_root=ROOT/'runs/2026-12-31-evtbnd'
    fp=rx_board['archive']
    inputs=board_root/'fpga/inputs.sha256'
    require(sha(inputs.read_bytes())==rx_board['config']['inputs_manifest']==member(fp,'hardware/inputs.sha256'),
            'RX build inputs do not match')
    for line in inputs.read_text().splitlines():
        h,name=line.split()
        require(h==member(fp,'hardware/'+name),'Wrong RX hardware source')
    for path,h in rx_board['files'].items():
        require(h==member(fp,'hardware/'+path.split('/')[-1]), 'Wrong RX RTL')
    for i in range(1,9):
        require(member(fp,f'comparison/frames_{i}.hex')==member('gds-rx-compare',f'compare/frames_{i}.hex'),
                'Unmatched RX stimulus parent')
    require(sha((board_root/'verilator.log').read_bytes())==sha((board_root/'xsim.log').read_bytes())
            ==member(fp,'reference.log')==member(fp,'package/vectors.txt') and
            member(fp,'hardware/frames.mem')==rx_board['config']['frames_sha256'] and
            member(fp,'hardware/out/kv260-hbf-probe.bit.bin')==member(fp,'package/kv260-hbf-probe.bit.bin')
            ==rx_board['artifact_sha256'] and sha((board_root/'fpga/board.log').read_bytes())==member(fp,'KV-009/run.log')
            and member(fp,'package/SHA256SUMS')==sha((board_root/'fpga/MANIFEST').read_bytes()),'RX hardware link mismatch')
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

    eco_sim = 'gds-eco5-sim'
    raw = (ROOT/'wiki/evidence/eco5/sim.json').read_bytes()
    require(sha(raw) == member(eco_sim, 'sim.json'), 'Changed ECO simulation receipt')
    eco = json.loads(raw)
    for source in (eco_sim, 'gds-eco5-window'):
        require(member(source, 'rx/measured.txt') == member(source, 'rx/verilator.txt')
                == member('gds-rx-compare', 'compare/measured.txt') == eco['rx']['measured_sha256'],
                'Event simulation mismatch')
        for i in range(1,9):
            name = f'stimulus_{i}.hex'
            require(member(source, 'rx/'+name)==member('gds-rx-compare', 'compare/'+name), 'Different input stream')
    for key in ('duoq','tagq'):
        fp = 'gds-fpga-'+key
        require(member(eco_sim,key+'/reference.hex')==proof['tileq']['sha256']
                and member(fp,'xsim.log')==member(fp,'verilator.log')==eco[key]['measured_sha256'],
                'Wrong queued reference')
        for i,digest in enumerate(proof['tileq']['logs']):
            require(member(eco_sim, f'{key}/xsim/x{i}.log')==digest==member(eco_sim,f'{key}/verilator/v{i}.log'),
                    'Different directory status or counters')

    for build, settings in db.execute("""SELECT build,configuration FROM rtl_build
                                    WHERE json_extract(configuration,'$.campaign') IN ('P0','ECO5','ECO7')"""):
        cfg = json.loads(settings)
        name = build.removeprefix('gds-')
        base, recipe = name.split('-')
        latest = cfg['campaign']=='ECO5'
        series = cfg['campaign'].lower()
        source = 'gds-eco5-window' if base in ('evtcmp','evtbnd') else eco_sim if latest else sim
        directory = cfg['campaign']=='ECO7'
        if directory:
            source = 'gds-eco7-slices' if base.startswith('slice') else 'gds-eco7-sim'
        data = load('records/streamout/' + build + '.json')
        info = data['run']
        require(sha((json.dumps(info,indent=2)+'\n').encode()) == member(build, 'route/completed.json')
                and info['name']==name and info['top']==data['stream']['top'] and recipe==cfg['recipe']
                and info['period']==cfg['period_ps'] and info['hold_post']==cfg.get('generator_hold_ps',cfg['hold_margin_ps'])
                and info['hold_pre']==cfg['pre_hold_ps'] and cfg['libraries']==member('gds-pvt','library.json'),
                'Inconsistent physical run ' + build)
        sweeps = db.execute("""SELECT count(*),count(DISTINCT period_ps) FROM eng_gds_sweep
                               WHERE build=? AND archive=?""", (build, 'gds-'+series+'-sta')).fetchone()
        require(tuple(sweeps)==((22,11) if directory else (10,5)), 'Missing P0 sensitivity data')
        board = {'tile':'KV-005','tileq':'KV-006','duoq':'KV-007','tagq':'KV-008','evtbnd':'KV-009',
                 'capq':'KV-010','pick0':'KV-011','sliceq':'KV-012','slice0':'KV-013'}.get(base)
        if board=='KV-009':
            require(rx_board['files']==load('records/builds/'+build+'.json')['files'],
                    'Hardware evidence assigned to a different RX version')
        prior = cfg.get('rtl_parent',cfg.get('baseline'))
        mode = 'RTL' if 'rtl_parent' in cfg else 'physical'
        status = 'Same mapped netlist as parent'
        if mode == 'RTL':
            require(sha((ENG/'gds'/series/(base+'.patch')).read_bytes()) == cfg['candidate_patch']
                    == member(build, 'synth/candidate.patch'), 'RTL diff mismatch')
            rx = base.startswith(('rx','evt'))
            scope = str(cfg['crc_chunk_bits'])+'-bit CRC groups' if rx else ('Directory, NP_Q=LAT_Q=1' if base.endswith('q') else 'Probe, NP_Q=LAT_Q=0')
            status = board+' passed' if board else 'RTL matched'
            if directory:
                queue = int(base.endswith('q'))
                scope = f'Directory, NP_Q=LAT_Q={queue}'
                ref = proof['tileq' if queue else 'tile']
                dut = load('records/builds/'+build+'.json')
                require(not rx and prior=='gds-tileq-base' and recipe in ('base','core','fit')
                        and set(cfg['parameters'])=={'PL_LG=7',f'NP_Q={queue}',f'LAT_Q={queue}'}
                        and cfg['size_um']==info['size']==(96 if queue else 86.4)
                        and cfg['mapped_sha256']==member(source,base+'/synth/mapped.v')
                        and cfg['candidate_patch']==member(source,base+'/synth/candidate.patch')
                        and member(build,'reference.hex')==member(source,base+'/reference.hex')==ref['sha256'],
                        'Directory configuration or simulation source mismatch')
                for path, digest in dut['files'].items():
                    require(member(source,base+'/synth/src/'+path.split('/')[-1])==digest, 'Different simulation RTL')
                for i,digest in enumerate(ref['logs']):
                    require(member(source,f'{base}/xsim/x{i}.log')==digest==member(source,f'{base}/verilator/v{i}.log'),
                            'Directory trace differs from the queue reference')
                if base.startswith('slice'):
                    require(cfg['plane_patch']==sha((ENG/'gds/eco7/plane.patch').read_bytes())
                            ==member(source,base+'/synth/plane.patch')==member(build,'synth/plane.patch'),
                            'Plane encoding mismatch')
                if recipe=='fit':
                    require(cfg['pin_script']==member(build,'recipe/locked.tcl')==sha((ENG/'gds/eco7/locked.tcl').read_bytes())
                            and cfg['pin_lock']==396 and cfg['signal_layers']=='M2-M5'
                            and cfg['hold_margin_ps']==30 and cfg['generator_hold_ps']==25, 'Physical pin recipe mismatch')
                if board:
                    board_dut = load('records/builds/kv260-'+base+'.json')
                    require(dut['files']==board_dut['files']
                            and set(board_dut['config']['parameters'])==set(cfg['parameters'])|{'BLK_LG=10'},
                            'FPGA image does not match this directory')
            elif latest:
                if 'checkpoint' in info:
                    checkpoint = cfg['eco_checkpoint']
                    require(checkpoint=='gds-'+info['checkpoint'] and
                            info['source_odb_sha256']==cfg['eco_input']==member(checkpoint,'route/ss/eco.odb')
                            and member(build,'synth/mapped.v')==member(checkpoint,'synth/mapped.v'),
                            'Incorrect hold ECO checkpoint')
                    add('eng_storage_link',build,checkpoint,'Pre-route hold ECO input')
                require(prior==('gds-rx512-port' if rx else 'gds-tileq-base'), 'Wrong comparison parent')
                if base in eco:
                    require(cfg['mapped_sha256']==eco[base]['mapped_sha256']
                            and cfg['candidate_patch']==eco[base]['delta_sha256'], 'Different ECO source')
                if not rx:
                    dut = load('records/builds/'+build+'.json')
                    board_dut = load('records/builds/kv260-'+base+'.json')
                    require(dut['files']==board_dut['files']==eco[base]['rtl']
                            and set(cfg['parameters'])=={'PL_LG=7','NP_Q=1','LAT_Q=1'}
                            and set(board_dut['config']['parameters'])==set(cfg['parameters'])|{'BLK_LG=10'},
                            'Wrong FPGA DUT or queue settings')
            if not rx and (not latest or recipe=='base'):
                r = data['replay']
                if not directory:
                    ref = proof['tileq'] if latest else proof[base]
                require(r['key']==name and r['cycles']==ref['cycles']
                        and r['reference_sha256']==ref['sha256'], 'Wrong HBF replay')
                for i in range(8):
                    require(member(build, f'replay/{i}/vectors.hex') ==
                            sha(''.join(k+w+'\n' for k,w in runner.expected('kv260-tileq' if base.endswith('q')
                            else 'kv260-tile')[64*i:64*(i+1)]).encode()), 'Wrong replay shard')
            elif rx:
                width = (1024 if base=='evtwide' else 512) if latest else int(base[2:])
                require(cfg['crc_chunk_bits']==width, 'Wrong CRC width')
            replay = 'rx_replay' in data or 'replay' in data
            detail = 'Verilator and XSim agree. ' + ('Netlist replay passed.' if replay else 'This route has no gate replay.')
            if board in ('KV-006','KV-007','KV-008'):
                detail += ' The board wraps the same queued DUT.'
            if directory and board:
                detail += ' The KV260 image uses the same RTL files and queue parameters.'
            add('eng_candidate',build,prior,status,scope,detail,'Timing and geometry review')
            add('eng_storage_link',build,source,'RTL comparison')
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

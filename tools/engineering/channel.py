"""Verify a partial base die against the previous hierarchy, DEF, stream and two independent readers."""
import json
from .history import ROOT, require, sha


def populate(db, add, member):
    arc = 'gds-eco5-channel'
    base = 'run/detailDirect/'

    def receipt(file, path):
        content = (ROOT/'wiki/evidence/eco5'/file).read_bytes()
        require(sha(content) == member(arc, path), 'Changed channel receipt ' + file)
        return json.loads(content)

    a = receipt('assembly.json', base+'assembly.json')
    read = receipt('independent.json', base+'independent.json')
    limits = receipt('boundaries.json', 'run/boundaries.json')
    results = receipt('routes.json', 'run/routes.json')
    sim = json.loads((ROOT/'wiki/evidence/eco5/sim.json').read_text())['channel']
    require(sim['mapped_sha256']==member(arc, 'synth/mapped.v'), 'Channel netlist mismatch')
    for path, h in sim['rtl'].items():
        require(h==member(arc, 'synth/src/'+path.split('/')[-1]), 'Channel source mismatch')
    counts = {'GDS': 0, 'pin plan': 0}
    for view in sim['interfaces']:
        require(view['lef']==member(arc,'models/'+view['name']+'.lef'), 'Wrong macro pins')
        counts[view['source']] += view['pins']
    previous = db.execute('SELECT sha256,channels,channel_placements,pin_chain FROM eng_die_assembly WHERE top=?',
                          (a['top'],)).fetchone()
    require(tuple(previous)==(a['source'],a['channels'],a['channels']*a['children'],read['pin_chain'])
            and a['children']==read['retained_per_channel']
            and a['def_sha256']==member(arc,base+'routed.def')
            and a['sha256']==member(arc,base+a['file'])
            and all(a[k]==read[k] for k in ('top','sha256','channels','cells','std_per_channel','ram_abstracts'))
            and read['status']=='pass' and read['unresolved']==0 and a['missing'],
            'Base die readback mismatch')
    for boundary in limits:
        f = 'routed.def' if boundary['stage']=='detailDirect' else 'grt.def'
        require(boundary['def_sha256']==member(arc,'run/'+boundary['stage']+'/'+f), 'Wrong seam DEF')
    final, = [r for r in limits if r['stage']=='detailDirect']
    require(final['moved_or_swapped']==final['missing_pin_sites']==final['missing_or_wrong_rail']==0
            and all(r['uncovered_area_dbu2']==r['separate']==0 for r in a['seams'].values())
            and final['signals']==read['upper_signal_labels']==sim['ports']==a['seams']['50']['original']
            and final['power']==a['seams']['80']['original'], 'Incompatible signal or supply boundary')
    partial = a['partial']
    for field, name in [('open_db','odb.log'),('wire_sha256','wires.json'),('drawn_sha256','drawn.txt')]:
        require(results[field]==member(arc,base+name), 'Unverified wire list')
    require(results['drawn']==partial['drawn']==partial['readback']==sum(partial['layers'].values())
            and partial['wire_xor_dbu2']==0 and results['undrawn']>0
            and not results['routed'] and not results['signoff'], 'Overstated channel completion')
    pin_revision(add,member,a,counts,final,results,arc,base)
    from .integration import populate as integration
    integration(db,add,member)
    from .parents import populate as parents
    parents(db,add,member)
    for r in results['trials']:
        path='run/'+r['name']+'/'
        for field, name in [('log_sha256','route.log'),('guide_sha256','route.guide'),('def_sha256','grt.def')]:
            require(r[field]==member(arc,path+name), 'Wrong channel route or guides')
        add('eng_channel_grt',r['name'],a['top'],r['pdn'],r['layer'],r['iterations'],r['aligned'],
            r['guides'],r['length_um'],r['overflow'],r['setup_ps'],r['hold_ps'],r['electrical'],arc,path+'route.log')

def pin_revision(add,member,prior,counts,ports,reference,original,base):
    """Publish the latest partial die and retain the previous wire set for comparison."""
    arc='gds-eco6-channel'
    data=(ROOT/'engineering/records/channel-pins.json').read_bytes()
    require(sha(data)==member(arc,'results/overview.json'),'Changed pin study')
    study=json.loads(data)
    require(study['source']==member(original,'run/aligned/cts.def') and
            study['mapping']==member(arc,'results/mapping.csv')==
            sha((ROOT/'engineering/gds/eco6/mapping.csv').read_bytes()),'Wrong frozen floorplan or pin changes')
    a=study['assembly']
    reader=study['independent']
    prefix='run/facing/channel/detailDirect/'
    require(all(a[k]==prior[k]==reader[k] for k in ('top','channels','std_per_channel','cells','ram_abstracts'))
            and a['source']==prior['source'] and a['channel']==prior['channel']
            and a['sha256']==reader['sha256']==member(arc,prefix+a['file'])
            and study['assembly_record']==member(arc,prefix+'assembly.json')
            and study['independent_record']==member(arc,prefix+'independent.json')
            and reader['status']=='pass' and reader['unresolved']==0 and a['missing']
            and reader['retained_per_channel']==prior['children'] and reader['pin_chain']==128
            and a['seams']['50']['original']==ports['signals']==reader['upper_signal_labels']
            and a['seams']['80']['original']==ports['power']
            and all(s['uncovered_area_dbu2']==s['separate']==0 for s in a['seams'].values()),
            'Revised GDS hierarchy or boundary differs')
    plans={p['name']:p for p in study['plans']}
    require(len(study['plans'])==3 and set(plans)=={'control','north','facing'} and
            plans['control']['wire_sha256']==reference['wire_sha256'],'Different routing baseline')
    used=plans['facing']
    partial=a['partial']
    require(a['def_sha256']==used['direct'] and partial['readback']==used['summary']['drawn']
            and dict(used['summary'],readback=partial['readback'])==partial,'Unverified GDS wires')
    add('eng_channel_layout',a['top'],a['channel'],arc,prefix+a['file'],a['sha256'],a['source'],a['channels'],
        a['std_per_channel'],counts['GDS'],counts['pin plan'],ports['signals'],ports['power'],
        used['signal_nets'],partial['drawn'],used['undrawn'],partial['with_plan'],0,0)
    for name,p in plans.items():
        root='run/'+name+'/'
        d=root+'channel/detailDirect/'
        for key,f in [('direct','routed.def'),('wire_sha256','wires.json'),('drawn_sha256','drawn.txt'),
                      ('open_db','odb.log')]:
            require(p[key]==member(arc,d+f),'Wrong partial DEF or readback')
        require(p['plan']==member(arc,root+'plan.json') and
                p['views']==member(arc,root+'scripts/channel/interfaces.json'),'Stale pin plan')
        for lef,digest in p['changes'].items():
            require(lef in ('ucie_adapter_wrap.lef','hbf_rd_core.lef') and digest==member(arc,root+'scripts/channel/'+lef),
                    'Unexpected macro change')
        s=p['summary']
        require(p['signal_nets']==reference['connected_terminals']==s['drawn']+p['undrawn']
                and reference['drawn']+p['added']-p['retired']==s['drawn']==sum(s['layers'].values())
                and s['drawn']-s['with_plan']==prior['partial']['drawn']-prior['partial']['with_plan']
                and p['moved']==sum(x['moved'] for x in p['groups'].values())
                and p['undrawn']>0 and not p['routed'] and not p['signoff'] and not s['wire_xor_dbu2'],
                'Incorrect wire count or claim of closure')
        gds={'control':(original,base+prior['file'],prior['sha256']),
             'facing':(arc,prefix+a['file'],a['sha256'])}.get(name,(None,None,None))
        add('eng_channel_pin_eco',name,a['top'],p['moved'],s['drawn'],p['added'],p['retired'],p['undrawn'],
            s['with_plan'],s['length_um'],arc,d+'routed.def',p['direct'],*gds)
    long_runs=(ROOT/'engineering/records/channel-iterations.json').read_bytes()
    require(sha(long_runs)==member('gds-eco6-final','results/final.json'),'Wrong extended trial receipt')
    extra=json.loads(long_runs)
    require({r['name'] for r in extra}=={'facing-10','wide-20'} and len(extra)==2,'Partial trial set')
    for r in study['runs']+extra:
        root='run/'+r['plan']+'/channel/'+r['sub']+'/'
        package={1:'gds-eco6-route',6:'gds-eco6-more',10:'gds-eco6-final',20:'gds-eco6-final'}[r['iterations']]
        for key,f in [('log_sha256','route.log'),('guide_sha256','route.guide'),('def_sha256','grt.def')]:
            require(r[key]==member(package,root+f),'Unverified guide or log')
        require(sum(r['by_layer'].values())==r['overflow'] and r['guides']==used['signal_nets'],
                'Incomplete global routing report')
        add('eng_channel_grt',r['name'],a['top'],1,r['layer'],r['iterations'],1,r['guides'],r['length_um'],
            r['overflow'],r['setup_ps'],r['hold_ps'],r['electrical'],package,root+'route.log')
        if r in extra:
            require(r['iterations'] in (10,20) and r['passes'] and all(0<i<=r['iterations'] for i in r['passes']),
                    'Invalid iteration counts')
            add('eng_channel_iteration',r['name'],sum(r['passes']),json.dumps(r['passes']),
                len(r['relaxed_ndr']),json.dumps(r['relaxed_ndr']))
        for layer,value in r['by_layer'].items():
            add('eng_channel_overflow',r['name'],layer,value)

    for c in study['ss']:
        root='run/'+c['trial'].split('-')[0]+'/channel/'
        path=root+'estimate/'
        require(c['odb']==member('gds-eco6-more',root+'six/grt.odb')
                and c['sta']==member(arc,path+'sta.log')
                and all(c[k]['sha256']==member(arc,path+k+'.rpt') for k in ('setup','hold')),
                'Unverified SS timing input or report')
        add('eng_channel_ss',c['trial'],c['edge'],c['inner'],c['io'],
            *(c[k][key] for k in ('setup','hold') for key in ('slack_ps','start','end')),arc,path+'sta.log')

    contacts=(ROOT/'engineering/records/channel-contacts.json').read_bytes()
    require(sha(contacts)==member('gds-eco6-final','results/contacts.json'),'Changed endpoint audit')
    audit=json.loads(contacts)
    require(audit['def_sha256']==a['def_sha256'] and audit['wires']==used['wire_sha256'] and
            audit['nets']==partial['drawn']==sum(audit['pairs'].values())==sum(audit['interfaces'].values())
            and audit['endpoints']==2*audit['nets']==sum(audit['terminals'].values()),
            'Wrong terminal count or route')
    for path,h in audit['inputs'].items():
        name=path.split('/')[-1]
        want=used['changes'][name] if name in used['changes'] else member(original,path)
        require(h==want,'Endpoint model mismatch for '+path)
    totals={kind:0 for kind in audit['terminals']}
    planned=0
    for pair,count in audit['pairs'].items():
        first,second=pair.split(' to ')
        if 'plan' in (first,second):
            planned+=count
        totals[first]+=count
        totals[second]+=count
        add('eng_channel_contacts',a['top'],first,second,count)
    require(totals==audit['terminals'] and planned==partial['with_plan'],'Wrong planned contact count')

    raw=(ROOT/'engineering/records/channel-stopped.json').read_bytes()
    stopped=json.loads(raw)
    bundle='gds-eco6-final'
    report='run/facing/channel/final/'
    require(sha(raw)==member(bundle,'results/stopped.json') and stopped['state']=='stopped'
            and stopped['log']==member(bundle,report+'route.log') and
            sha((str(stopped['exit_code'])+'\n').encode())==member(bundle,report+'exit.rc')
            and stopped['name'] not in {v['name'] for v in extra},'Invalid stopped run')
    add('eng_channel_stop',stopped['name'],a['top'],stopped['started'],stopped['passes'],json.dumps(stopped['ndr']),
        stopped['exit_code'],stopped['reason'],bundle,report+'route.log')

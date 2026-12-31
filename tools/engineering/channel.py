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
    add('eng_channel_layout',a['top'],a['channel'],arc,base+a['file'],a['sha256'],a['source'],a['channels'],
        a['std_per_channel'],counts['GDS'],counts['pin plan'],final['signals'],final['power'],
        results['connected_terminals'],results['drawn'],results['undrawn'],partial['with_plan'],0,0)
    for r in results['trials']:
        path='run/'+r['name']+'/'
        for field, name in [('log_sha256','route.log'),('guide_sha256','route.guide'),('def_sha256','grt.def')]:
            require(r[field]==member(arc,path+name), 'Wrong channel route or guides')
        add('eng_channel_grt',r['name'],a['top'],r['pdn'],r['layer'],r['iterations'],r['aligned'],
            r['guides'],r['length_um'],r['overflow'],r['setup_ps'],r['hold_ps'],r['electrical'],arc,path+'route.log')

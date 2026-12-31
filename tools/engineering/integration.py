"""Tie a mixed-stage hierarchy to its baseline, parent layouts and routed directory."""
import json
from .history import ROOT, ENG, require, sha


def populate(db, add, member):
    release = 'gds-eco7-assembly'
    rev = 'ECO7'

    def receipt(name, source=None, archive=release):
        raw = (ROOT/'wiki/evidence/eco7'/name).read_bytes()
        require(sha(raw)==member(archive, source or name), 'Changed integration evidence '+name)
        return json.loads(raw)

    a = receipt('assembly.json')
    b = receipt('independent.json')
    links = receipt('contacts.json')
    results = receipt('results.json')
    updated = receipt('search.json','search/final.json','gds-eco7-search')
    lineage = ''.join(member('gds-eco7-read','seat/read/cts.'+ext)+'  seat/read/cts.'+ext+'\n'
                      for ext in ('odb','def'))
    require(sha(lineage.encode())==updated['lineage']==member('gds-eco7-search','search/lineage.sha256'),
            'Guide search used a different CTS checkpoint')
    base = db.execute('SELECT sha256,channels,drawn,undrawn FROM eng_channel_layout WHERE top=?',(a['top'],)).fetchone()
    require(tuple(base)==(a['base'],a['channels'],a['straight'],a['remaining']), 'Wrong channel parent')
    require(b['status']=='pass' and a['reader'].startswith('KLayout ') and b['reader'].startswith('gdstk ')
            and all(a[n]==b[n] for n in ('sha256','top','cells','channels','directory_positions','directory_pins',
                                         'directory_sha256','unresolved','upper_std_cells'))
            and a['sha256']==member(release,a['file']) and a['unresolved']==0 and not a['fully_routed']
            and not a['signoff'] and b['abstract_types']==29 and a['read_reparented']==b['read_children']==12,
            'Assembly identity or scope mismatch')
    prev = receipt('original.json','children/hbf_rd_dir.json','gds-eco7-models')
    slot = receipt('slot.json','fitview/hbf_rd_dir.json')
    require(all(slot[k]==prev[k] for k in ('size','pins','power')) and slot['size']==[86.4,86.4]
            and len(slot['pins'])==a['directory_pins']==396 and sum(map(len,slot['power'].values()))==a['directory_stripes']==64
            and a['directory_positions']==a['channels']*4==64 and a['directory']=='gds-slice0-fit'
            and a['directory_sha256']==slot['sha256']==member(a['directory'],'layout/hbf_rd_dir.gds'),
            'Directory outline, supplies or pins differ')
    require(db.execute("""SELECT count(*) FROM eng_p0 WHERE build=? AND replay='pass' AND board_job='KV-013'
                           AND worst_setup_ps<0 AND max_electrical=0""",(a['directory'],)).fetchone()[0]==1,
            'Wrong physical directory or board claim')
    require(links['nets']==a['straight']==sum(links['pairs'].values()) and links['endpoints']==2*links['nets']
            and links['def_sha256']==member('gds-eco6-channel','run/facing/channel/detailDirect/routed.def'),
            'Channel endpoints changed')
    placed = sum(v for k,v in links['pairs'].items() if 'placed' in k)
    add('eng_integration',rev,a['top'],release,a['file'],a['sha256'],a['base'],a['channels'],a['cells'],
        a['directory'],a['directory_positions'],a['directory_pins'],a['directory_stripes'],a['upper_nets'],
        a['straight'],a['remaining'],a['straight']-placed,placed,b['abstract_types'],a['unresolved'],0,0)
    declared = {p['name']:p for p in json.loads((ENG/'records/eco7-models.json').read_text())}
    geometry = {p['block']:p for p in a['parents']}
    require(set(geometry)==set(declared)=={p['parent'] for p in results['parents']}
            and sum(p['signal_pins'] for p in a['parents'])==a['signal_pins']==19879
            and sum(p['sram_instances'] for p in a['parents'])==a['new_sram_instances']==71
            and sum(p['std_cells'] for p in a['parents'])==a['new_std_cells'],'Incomplete parent layouts')
    for result in results['parents']:
        block = result['parent']
        p, rtl = geometry[block], declared[block]
        root = 'macro/'+p['tag']+'/'
        require(rtl['interface_sha256']==result['interface']==member('gds-eco7-models',root+'interface.json')
                and rtl['linked_netlist']==result['netlist']==member('gds-eco7-models',root+'locked.v')
                and rtl['logic']==result['mapped'] and p['signal_pins']==rtl['pins'] and p['period_ps']==rtl['period']
                and p['source_def']==member(result['archive'],result['source'])
                and p['sha256']==member(result['layout_archive'],result['layout'])
                and p['components']==p['std_cells']+p['sram_instances']+len(p['read_children'])
                and b['child_counts'][block+'_ECO7']==1,'Parent source mismatch '+block)
        if block=='hbf_rd_core':
            results['other_guides'].extend((result['guide'],updated['alternate']))
            require(updated['guide']['nets']==result['guide']['nets']
                    and updated['guide']['overflow']<result['guide']['overflow'],
                    'Read-core routing comparison mismatch')
            result=dict(result,guide=updated['guide'],corners=updated['corners'])
        g = result['guide']
        require(g['log_sha256']==member(g['archive'],g['log']),'Wrong guide '+block)
        deck = result['deck'] or {}
        if deck:
            require(sha((json.dumps(deck,indent=1)).encode())==member(result['archive'],'newdeck/deck.json')
                    and deck['rules_checked']==266 and deck['top']==block+'_ECO7','Deck mismatch')
        add('eng_parent_stage',rev,block,result['netlist'],p['period_ps'],result['mapped'],p['std_cells'],
            p['signal_pins'],p['sram_instances'],len(p['read_children']),result['stage'],result['timing'],p['stage'],
            result['archive'],result['source'],result['layout_archive'],result['layout'],g['archive'],g['log'],
            g['nets'],g['overflow'],result['drc'],deck.get('violations'),deck.get('wires'))
        require({r['corner'] for r in result['corners']}=={'SS','FF'},'Missing parent timing view')
        for c in result['corners']:
            arc=c['archive']
            folder=c['log'].rsplit('/',1)[0]+'/'
            high,low=c['setup'],c['hold']
            require(member(arc,c['log'])==c['log_sha256'] and member(arc,c['sdc'])==c['sdc_sha256']
                    and member(arc,folder+'electrical.rpt')==c['electrical_sha256']
                    and all(member(arc,v['report'])==v['sha256'] for v in (high,low)), 'STA evidence mismatch')
            if result['timing']=='extracted':
                require(c['spef']==member(arc,folder+'routed.spef') and c['power_mw']>0,'Missing RC extraction')
                member(arc,folder+'power.rpt')
            else:
                require(c['power_mw'] is None and g['overflow']>0,'Unqualified power or route claim')
            add('eng_parent_corner',rev,block,c['corner'],high['slack_ps'],low['slack_ps'],c['electrical'],c['power_mw'],
                high['start'],high['end'],low['start'],low['end'],arc,c['log'],c['sdc'],high['report'],low['report'])
    names = ('Buffered read core','Data with delay buffers','Data with shorter clock tree',
             'Provisional adapter','Read core before iterations','Read core with diamond placement')
    for label,guide in zip(names,results['other_guides'],strict=True):
        require(guide['log_sha256']==member(guide['archive'],guide['log']),'Wrong trial guide')
        add('eng_parent_trial',rev,label,guide['archive'],guide['log'],guide['nets'],guide['wire_um'],guide['overflow'])
    for name,number in results['stopped'].items():
        require(number>0 and not db.execute('SELECT 1 FROM eng_gds WHERE build=?',('gds-'+name,)).fetchone(),
                'Stopped route promoted to GDS')
        member('gds-eco7-trials','trials/stage/runs/'+name+'/ss/route.log')

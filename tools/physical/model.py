"""V10.1 physical inventory. The V10 release review remains the source of decisions."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import sqlite3

from .capture import ROOT, OUT, FLOOR, require

SCHEMA = ROOT/'db/physical.sql'
POLICY = ROOT/'physical/scope.json'
INPUTS = [SCHEMA, POLICY, OUT, Path(__file__), Path(__file__).with_name('capture.py')]
WIKI = ROOT/'wiki/physical'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def populate(db):
    db.executescript(SCHEMA.read_text())
    report, scope = (json.loads(p.read_text()) for p in (OUT,POLICY))

    def add(table,*args):
        db.execute('INSERT INTO ppa_'+table+' VALUES ('+','.join('?' for _ in args)+')',args)

    add('package',scope['package'],report['revision'],'ASAP7 predictive 7 nm','README.md',
        digest(POLICY),digest(OUT))
    for path,blob in report['files'].items():
        add('source',path,blob)
    for k,(name,copies,w,h,src) in scope['dies'].items():
        add('die',k,scope['package'],name,copies,w,h,src)
    for row in scope['outside']:
        add('exclusion',*row)
    groups = {}
    for die,by_function in scope['groups'].items():
        for name,keys in by_function.items():
            for key in keys.split():
                require((die,key) not in groups, 'Duplicate function '+key)
                groups[die,key] = name
    # Match by immutable run. Some layout keys differ from the IP module name.
    baselines = {run:(target,block,stage,cells,macros,note) for run,target,block,stage,cells,macros,note
                 in db.execute("""SELECT p.run,p.id,p.block,p.stage,o.cells,o.macros,l.note
                    FROM pnr p JOIN eng_original_layout o ON p.id=o.target JOIN layout_en l USING(block)""")}
    mapping = {}
    for r in report['blocks']:
        target,block,stage,cells,macros,note = baselines[r['run']]
        key = r['key']
        # The legacy Markdown formatter writes zero macros as a blank field.
        if macros is None and r['macros']==0:
            macros=0
        require((cells,macros,stage)==(r['cells'],r['macros'],{'drawn':'wires drawn'}.get(r['stage'],r['stage'])),
                'Layout baseline mismatch '+key)
        mapping[key] = block
        notes = ' '.join(r['remarks'])
        if cells is None:
            notes += ' Catalog count unavailable. The floorplan reports zero own cells and 15 child macros.'
        add('block',block,key,r['module'],r['what'],target,r['run'],r['floor_run'],stage,r['size_phase'],
            cells,macros,r['aim_ps'],r['quick_mhz'] or r['mhz'] or None,r['mw'],r['drc'],
            'No public deck',r.get('gds'),note,notes.strip())
        for kind,entries in [('stage','reports'),('corner','corners'),('input','sources')]:
            for entry in r[entries]:
                add(kind,block,*entry)
        for die,n in r['count'].items():
            add('placement',die,block,groups.pop((die,key)),n)
    require(not groups,'Unused group assignments')
    for r in report['blocks']:
        for child,qty in r['children'].items():
            add('child',mapping[r['key']],mapping.get(child,child),qty)
    for x in report['gaps']:
        portion = scope['estimated_logic_mm2'].get(x['id'])
        if portion is not None:
            require(str(portion) in x['source'],'Recheck separated logic budget '+x['id'])
        add('gap',x['die'],x['id'],x['name'],x['part'],x['count'],x['cells_mm2'],x['needs_mm2'],
            x['place_mm2'],portion,x['source'],FLOOR)
    for key,(library,*shapes) in scope['memory_shapes'].items():
        for n,w,b in shapes:
            add('memory',mapping[key],f'ram2p_{w}x{b}','RAM macro',n,w,b,f'lay/{library}/ram2p_{w}x{b}.lef')
    for x in report['rams']:
        block = {'hbf_wr_dat':'hbf_dat','hbf_blk_ram':'hbf_blk'}.get(x['block'],x['block'])
        add('memory',block,x['block']+'.'+x['name'],'Logical RAM',x['count'],x['words'],x['bits'],
            'results/hbf_top_rams.json')
    for n,w,b in scope['link_logical']:
        add('memory','hbf_link_dev',f'Link buffer {w}x{b}','Logical RAM',n,w,b,'lay/link/rams/rams.sv')
    add('memory','ucie_adapter_wrap','Retry buffer','Logical RAM',1,64,2032,'lay/host/rams_adapter/ram2p_64x127.lef')
    db.executescript("""
    INSERT INTO ppa_requirement SELECT id,ard,soc,subsystem,ip,title,implementation,verification,
      verification_status,conditions,passed,evidence_rows FROM sdd_status ORDER BY id;
    INSERT INTO ppa_plan SELECT requirement,plan,role,revision FROM ma_trace ORDER BY requirement,plan;
    INSERT INTO ppa_link SELECT id,block,relation,path FROM sdd_layout ORDER BY id,block,path;
    INSERT INTO ppa_link SELECT DISTINCT p.requirement,b.block,'physical scope',''
      FROM physical_link p JOIN ppa_block b ON p.pnr=b.target
      WHERE NOT EXISTS(SELECT 1 FROM sdd_layout l WHERE l.id=p.requirement AND l.block=b.block)
      ORDER BY p.requirement,b.block;
    INSERT INTO ppa_build SELECT h.build,h.block,h.stage,h.label,h.rtl,h.build_sha256,h.inputs_vs_snapshot,
      h.routed_instances,r.utilization_percent,h.area_um2,s.cells,s.area_um2,h.selected
      FROM eng_history h LEFT JOIN eng_route_summary r ON r.id=h.build
      LEFT JOIN eng_synthesis s ON s.version=h.rtl ORDER BY h.build;
    INSERT INTO ppa_build_requirement SELECT build,requirement FROM eng_build_scope ORDER BY 1,2;
    INSERT INTO ppa_trial SELECT c.build,t.name,t.corner,t.period_ps,t.setup_ps,t.hold_ps,t.setup_tns_ps,
      t.drc,t.electrical,t.report,t.routing_report FROM physical_trial t JOIN eng_corner c ON c.trial=t.name ORDER BY 1,2;
    INSERT INTO ppa_change SELECT id,kind,block,before_id,after_id,cause,change_summary,residual_risk FROM eng_eco ORDER BY id;
    INSERT INTO ppa_impact SELECT eco,requirement,relation FROM eng_impact ORDER BY 1,2;
    INSERT INTO ppa_power_sample SELECT record_key,block,build,mode,corner,method,technology,voltage_v,
      temp_c,frequency_hz,workload,activity_method,total_mw,provenance,source FROM eng_power ORDER BY record_key;
    """)
    for gap,(req,plan) in scope['candidate_links'].items():
        add('candidate',gap,req,plan)


def check(db):
    def rows(query):
        return [tuple(r) for r in db.execute(query)]
    require(rows('SELECT scope_sha256,reports_sha256 FROM ppa_package')==[(digest(POLICY),digest(OUT))],
            'Stale physical inputs')
    require(rows('SELECT count(*),count(catalog_cells) FROM ppa_block_status')==[(53,52)],
            'Missing physical reports')
    require(not rows("""SELECT b.block FROM ppa_block_status b WHERE b.leaf_macros<0
           OR (b.catalog_cells IS NOT NULL AND (b.cells IS NOT b.catalog_cells OR b.macros IS NOT b.catalog_macros))
           OR b.cells IS NULL"""),'Block count mismatch')
    require(not rows("""SELECT p.die,c.child FROM ppa_child c JOIN ppa_placement p ON p.block=c.parent
           LEFT JOIN ppa_placement t ON t.die=p.die AND t.block=c.child
           WHERE t.copies IS NOT p.copies*c.copies"""), 'Nested block copy mismatch')
    require({r[0] for r in rows('SELECT design_key FROM ppa_unplaced')}==
            set(json.loads(POLICY.read_text())['excluded_layouts'].split()), 'Review unplaced blocks')
    require(rows('SELECT die,die_cells,gaps FROM ppa_die_totals ORDER BY die')==
            [('base',28031056,3),('compute',686868742,10)],'Die count mismatch')
    require(rows('SELECT counted_dies,standard_cells FROM ppa_package_totals')==[(6,1485861708)],'Package mismatch')
    require(rows("SELECT leaf_macros FROM ppa_die_totals WHERE die='base'")==[(2496,)],'Base macro count')
    require(rows("SELECT bits_per_die FROM ppa_memory_totals WHERE die='base'")==[(201891840,)],'Base RAM bits')
    require(not rows("""SELECT i.block FROM ppa_inventory i WHERE i.die='compute' AND i.leaf_macros !=
           (SELECT coalesce(sum(m.quantity),0) FROM ppa_memory m WHERE m.block=i.block AND m.basis='RAM macro')"""),
           'Incomplete compute RAM accounting')
    require(rows("SELECT count(*) FROM ppa_link WHERE rtl!=''")==[(139,)], 'Missing RTL links')
    require(rows("SELECT count(*) FROM ppa_trial")==rows("SELECT count(*) FROM eng_corner"),'Missing routed trials')
    require(rows("SELECT count(*) FROM ppa_plan")==rows("SELECT count(*) FROM ma_allocation"),'Missing MA links')


def query(db,sql):
    cursor = db.cursor()
    cursor.row_factory=sqlite3.Row
    return [dict(row) for row in cursor.execute(sql)]


def csv_text(rows):
    stream=io.StringIO()
    writer=csv.DictWriter(stream,list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()

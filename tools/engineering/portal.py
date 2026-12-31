"""Offline release browser and compact wiki index. SQL remains the source for all counts."""
from pathlib import Path
import csv
import io
import json
from .advice import rows,cards
from .history import ROOT,catalogs,require


def sync_probe(attempts):
    """A matching replay confirms a design failure. Keep that distinction in all histories."""
    job=next((r for r in attempts if r['id']=='KV-017'),None)
    if not job:
        return None
    receipt=json.loads((ROOT/'wiki/evidence/eco11/kv260.json').read_text())
    require(job['build']==receipt['build']=='kv260-sync'
            and job['outcome']==receipt['design_state']=='failed' and receipt['state']=='pass'
            and job['log_sha256']==receipt['log_sha256'] and job['restored']==receipt['restored']
            and 0<receipt['n30_failures']==sum(receipt['case_failures'])<=receipt['seeds'],
            'KV-017 design failure and replay evidence disagree')
    return receipt


def parent_synthesis(db):
    """Pair matching synthesis targets, keeping plane parameters and RX choices distinct."""
    mappings=rows(db,"""SELECT s.*,v.label,prior.label AS previous_label FROM eng_parent_synthesis s
                        JOIN rtl_version v ON v.id=s.version LEFT JOIN eng_parent_model m ON m.version=s.version
                        LEFT JOIN rtl_version prior ON prior.id=m.previous ORDER BY s.block,s.source,s.build""")
    by_id={m['build']:m for m in mappings}
    for item in mappings:
        if item['source'] not in ('sdd','rtl-sdd'):
            continue
        local=by_id.get(item['build'].replace('-sdd-','-worktree-'))
        require(local and local['source']==item['source'].replace('sdd','worktree')
                and local['block']==item['block'] and local['period_ps']==item['period_ps'],
                'Missing matching worktree synthesis for '+item['build'])
        item['local_build']=local['build']
    return mappings


def adapter_stream(db):
    streams=rows(db,"SELECT * FROM eng_adapter_stream WHERE build='eco11-adapter-syncadapter'")
    return streams[0] if streams else None


def upper_overlay(db, revision='ECO10'):
    """Keep the original assembly and the upper wiring revision individually restorable."""
    predecessor={'ECO10':'ECO8','ECO11':'ECO10'}[revision]
    archive=f'gds-{revision.lower()}-assembly'
    member=f'delivery/hbf_base_die_{revision}_partial.gds.gz'
    row=db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',(archive,member)).fetchone()
    if not row:
        return None
    folder=ROOT/'wiki/evidence'/revision.lower()
    layout,contacts,readback=[json.loads((folder/(name+'.json')).read_text())
                              for name in ('assembly','contacts','independent')]
    if predecessor=='ECO8':
        base=db.execute("""SELECT a.sha256,l.open_per_channel FROM eng_candidate_layout l JOIN eng_member a
                           ON a.archive=l.archive AND a.path=l.member WHERE revision='ECO8'""").fetchone()
    else:
        base=db.execute('SELECT sha256,remaining FROM eng_upper_revision WHERE revision=?',(predecessor,)).fetchone()
    require(base and base[0]==layout['base'] and row[0]==layout['sha256']==readback['sha256']
            and readback['status']=='pass' and readback['unresolved']==0
            and member=='delivery/'+layout['file'] and layout['channels']==readback['channels']
            and layout['drawn']==contacts['nets']==readback['upper_drawn']
            and layout['remaining']==contacts['open_per_channel']==readback['upper_open']
            and layout['added']==contacts['new']==sum(contacts['new_by_interface'].values())
            and layout['remaining']+layout['added']==base[1]
            and layout['drawn']+layout['remaining']==layout['upper_nets']
            and not layout['fully_routed'] and not layout['signoff'],'Inconsistent upper wiring summary')
    pending={}
    if revision=='ECO11':
        residual=json.loads((folder/'residual.json').read_text())
        pending=residual['groups']
        require(residual['sha256']==layout['def_sha256']
                and residual['remaining']==layout['remaining']==sum(pending.values()),
                'Mismatched open nets in ECO11')
    return dict(revision=revision,predecessor=predecessor,base=base[0],previous_open=base[1],
                archive=archive,member=member,sha256=row[0],channels=layout['channels'],
                drawn=layout['drawn'],remaining=layout['remaining'],added=layout['added'],pending=pending,
                interfaces=contacts['new_by_interface'],added_vias=readback['overlay_vias'],
                pins=readback['pins'],abstract_types=readback['abstract_types'])


def data(db):
    q=lambda s:rows(db,s)
    attempts=q('SELECT * FROM eng_attempt ORDER BY started DESC')
    prior=upper_overlay(db)
    latest=upper_overlay(db,'ECO11')
    return dict(
        versions=q('SELECT v.*,count(f.path) AS files FROM rtl_version v LEFT JOIN rtl_file f ON f.version=v.id GROUP BY v.id ORDER BY label'),
        files=q('SELECT * FROM rtl_file ORDER BY version,path'),
        streams=q("SELECT * FROM eng_gds_status ORDER BY kind DESC,build"),
        grid=q("SELECT * FROM eng_grid ORDER BY activity,build,corner DESC"),
        changes=q("SELECT * FROM eng_gds_delta ORDER BY build"),
        candidates=q("SELECT * FROM eng_candidate_delta ORDER BY build"),
        sensitivity=q("SELECT * FROM eng_gds_sweep ORDER BY build,period_ps,corner DESC"),
        assembly=q("SELECT * FROM eng_die_assembly")[0],
        channel=q("SELECT * FROM eng_channel_layout")[0],
        integration=q("SELECT * FROM eng_integration WHERE revision='ECO7'")[0],
        upperOverlay=latest or prior,
        previousUpper=prior if latest else None,
        parentSynthesis=parent_synthesis(db),
        adapterExtraction=q('SELECT * FROM eng_adapter_extraction ORDER BY build,corner DESC'),
        adapterStream=adapter_stream(db),
        checkoutReview=q("SELECT * FROM eng_parent_checkout_review ORDER BY label,capture,path"),
        fpgaImpl=q('SELECT * FROM eng_fpga_implementation ORDER BY job'),
        physicalChanges=q('SELECT * FROM eng_parent_physical_delta ORDER BY build'),
        displacement=q('SELECT * FROM eng_parent_displacement ORDER BY build,stage'),
        parentReview=q('SELECT * FROM eng_parent_review ORDER BY version'),
        parentRuns=q("""SELECT h.*,l.start_reason,l.in_candidate,l.matched_rtl_baseline
                       FROM eng_parent_history h JOIN eng_parent_lineage l USING(build)
                       ORDER BY CAST(substr(h.batch,4) AS INTEGER) DESC,h.batch DESC,h.block,h.arm,h.label"""),
        parentRegressions=q('SELECT * FROM eng_parent_test_history ORDER BY label,command,current'),
        eco11Regressions=q("""SELECT r.*,v.label,p.overhead_cycles,p.bound_cycles
                              FROM eng_eco11_regression r JOIN rtl_version v ON v.id=r.version
                              LEFT JOIN eng_eco11_plane_latency p USING(attempt)
                              ORDER BY r.suite,r.variant,r.seed"""),
        eco11Failures=q('SELECT * FROM eng_eco11_failure ORDER BY attempt,test'),
        eco11Stress=q("""SELECT s.*,v.label FROM eng_eco11_stress s
                         JOIN rtl_version v ON v.id=s.version ORDER BY s.seed"""),
        retryIsolation=q("""SELECT i.*,v.label FROM eng_retry_isolation i JOIN rtl_version v ON v.id=i.version
                            ORDER BY CASE i.variant WHEN 'sdd' THEN 1 WHEN 'host' THEN 2
                                     WHEN 'internal' THEN 3 WHEN 'both' THEN 4 WHEN 'localplane' THEN 5 END"""),
        retryProbe=json.loads((ROOT/'wiki/evidence/eco10/kv260.json').read_text())
                    if q("SELECT 1 FROM eng_attempt WHERE id='KV-016' AND build='kv260-retry'") else None,
        syncProbe=sync_probe(attempts),
        regionProbe=json.loads((ROOT/'wiki/evidence/eco9/fpga.json').read_text()),
        parentChecks=q('SELECT * FROM eng_parent_check ORDER BY version,test'),
        parentCorners=q("""SELECT e.*,p.power_warning,p.sha256 AS power_sha256
                        FROM eng_parent_estimate e LEFT JOIN eng_parent_power_report p
                        ON e.build=p.build AND e.corner=p.corner AND p.stage='global route'
                        ORDER BY e.build,e.corner DESC"""),
        parentSteps=q('SELECT * FROM eng_parent_step ORDER BY build,epoch,stage'),
        comparisons=q('SELECT * FROM eng_parent_comparison ORDER BY block,candidate'),
        candidateParents=q("""SELECT p.*,v.label,m.block,m.mapped_cells FROM eng_candidate_parent p
                            JOIN rtl_version v ON v.id=p.version JOIN eng_parent_model m USING(version) WHERE p.revision='ECO8' ORDER BY m.block"""),
        candidateLayout=q("""SELECT l.*,a.sha256 FROM eng_candidate_layout l JOIN eng_member a
                            ON a.archive=l.archive AND a.path=l.member WHERE revision='ECO8'""")[0],
        bankProbe=json.loads((ROOT/'wiki/evidence/eco8/fpga.json').read_text()),
        parents=q("SELECT * FROM eng_parent_status WHERE revision='ECO7' ORDER BY overflow"),
        parentTiming=q("SELECT * FROM eng_parent_corner WHERE revision='ECO7' ORDER BY block,corner DESC"),
        routing=q("""SELECT g.*,i.started,i.ndr_changes FROM eng_channel_grt g LEFT JOIN eng_channel_iteration i
                     USING(trial) ORDER BY aligned DESC,overflow,trial"""),
        pinPlans=q("SELECT * FROM eng_channel_pin_eco ORDER BY moved"),
        channelSS=q("SELECT * FROM eng_channel_ss ORDER BY trial"),
        contacts=q("SELECT * FROM eng_channel_contacts ORDER BY net_count DESC"),
        stops=q("SELECT * FROM eng_channel_stop ORDER BY trial"),
        components=q("SELECT * FROM eng_die_component ORDER BY cell"),
        p0=q("SELECT * FROM eng_p0 ORDER BY top,worst_setup_ps DESC"),
        endpoints=q("SELECT * FROM eng_p0_path ORDER BY build,corner DESC,mode DESC"),
        die=q("SELECT * FROM eng_die")[0],
        macros=q("SELECT * FROM eng_die_macro ORDER BY cell"),
        history=q("""SELECT h.*,b.configuration,x.variant,x.digest_kind,x.digest FROM eng_history h
                   JOIN rtl_build b USING(build) JOIN eng_build x ON x.id=b.build ORDER BY h.build"""),
        synthesis=q('SELECT * FROM eng_synthesis ORDER BY version'),
        original=q('''SELECT p.id,p.block,p.stage,p.run,p.impact,p.violations,l.cells,l.macros
                      FROM pnr p LEFT JOIN eng_original_layout l ON p.id=l.target ORDER BY p.block'''),
        traces=q("""SELECT t.*,e.title FROM eng_release_trace t JOIN requirement_en e USING(id) ORDER BY t.id"""),
        mapping=q('SELECT * FROM rtl_requirement ORDER BY requirement,version'),
        scope=q('SELECT * FROM eng_build_scope ORDER BY build,requirement'),
        observations=q('SELECT * FROM eng_observation ORDER BY build,test'),
        attempts=attempts,
        routes=q('''SELECT s.*,p.corner,p.setup_ps,p.hold_ps,p.report,p.period_ps,p.drc,p.electrical,p.setup_tns_ps
                  FROM eng_route_summary s JOIN eng_corner c ON c.build=s.id JOIN physical_trial p ON c.trial=p.name
                  ORDER BY s.selected DESC,s.variant,p.corner DESC'''),
        eco=q('SELECT e.*,r.status,r.passed,r.failed,r.pending FROM eng_eco e JOIN eng_review r ON e.id=r.eco ORDER BY e.id'),
        checks=q('SELECT * FROM eng_change_checks ORDER BY eco,test'),
        gates=q('SELECT * FROM eng_gate ORDER BY eco,criterion'),
        issues=q('SELECT * FROM eng_issue ORDER BY id'),
        decisions=q('SELECT * FROM eng_decision ORDER BY reviewed_utc DESC'),
        lessons=q('SELECT * FROM eng_lesson ORDER BY id'),
        links=q('SELECT * FROM eng_impact ORDER BY eco,requirement'),
        power=q('SELECT * FROM eng_power_by_requirement ORDER BY record_key'),
        delta=q('SELECT * FROM eng_power_comparison ORDER BY bit_error_rate'),
        storage=q('SELECT * FROM eng_storage_summary ORDER BY label'),
        archive=list(catalogs()),
        coverage=q('SELECT * FROM eng_coverage ORDER BY metric'),
        missing=q('SELECT * FROM eng_coverage_point WHERE hits=0 ORDER BY path,line,col'),
        advice=cards(db))

def render(db):
    template=Path(__file__).with_name('portal.html').read_text()
    return template.replace('__V10_DATA__',json.dumps(data(db),separators=(',',':'),ensure_ascii=False)
                            .replace('<',r'\u003c').replace('>',r'\u003e'))

def outputs(db):
    q=lambda s:rows(db,s)
    summary=q("""SELECT count(*) AS packages,sum(files) AS files,sum(original_bytes) AS raw,
        sum(compressed_bytes) AS compressed FROM eng_storage_summary""")[0]
    lines=['# Engineering status by RTL version','',
        '[ECO11 parent P&R](ParentECO11.md) · [ECO11 channel and GDS](ChannelECO11.md) · [Synchronized and local synthesis](SynthesisECO11.md) · [Read and write regressions](RegressionECO11.md) · [KV-017 retry failure](RetryECO11.md)','',
        '[ECO10 parent P&R and upper wiring](ParentECO10.md) · [KV-016 host retry](RetryECO10.md) · [Why P&R ran again](ParentECO9.md) · [ECO8 source and run comparison](ParentECO8.md) · [Open the offline release dashboard](../engineering.html) · [Directory and board evidence](DirectoryECO.md) · [Previous channel results](ChannelECO.md) · [P0 history](P0.md) · [Previous timing screen](Retiming.md) · [Earlier die](Closure.md) · [First GDS run](GDS.md) · [Operating guide](Engineering.md) · [SQL queries](../db/engineering_queries.sql)','']
    overlay=upper_overlay(db,'ECO11') or upper_overlay(db)
    if overlay:
        revision=overlay['revision']
        lines+=['## Current partial GDS','',
            f"[{revision} upper wiring](Parent{revision}.md) adds {overlay['added']:,} connections per channel to the {overlay['predecessor']} base. "
            f"Each of the {overlay['channels']} channels has {overlay['drawn']:,} drawn and "
            f"{overlay['remaining']:,} open upper nets. Read and data remain at CTS. "
            f"[Restore the partial GDS](../engineering.html#archive/{overlay['archive']}) · "
            f"[Inspect the independent readback](evidence/{revision.lower()}/independent.json)",'']
    adapter=adapter_stream(db)
    if adapter:
        lines+=['The [standalone ECO11 adapter](AdapterECO11.md) remains outside the partial die. '
                f"OpenROAD reported {adapter['router_drc']} router DRC markers. "
                f"The independent deck flagged {adapter['violations']:,} items, including "
                f"{adapter['wire_markers']:,} wire markers. "
                f'Signoff remains open. [Restore the adapter GDS](../engineering.html#archive/{adapter["archive"]})','']
    lines+=[
        'The version identifies the listed source bytes. The build adds a recipe and artifact. Each attempt has its own outcome. The original IP decisions remain independent. GDS counts exclude fillers and taps. Global routing counts show placed logic after CTS. Slack for those rows is estimated. The snapshot comparison covers shared file paths. A file outside the snapshot can still be verified against its archived build inputs.','',
        '## Implementations','','| RTL | Build | Block | Stage | Inputs vs captured commit | Cell count | Setup / hold (ps) |',
        '|---|---|---|---|---|---:|---|']
    for r in q("""SELECT h.*,t.compared_inputs,t.changed_inputs,t.outside_snapshot FROM eng_history h
                   LEFT JOIN eng_parent_review t ON h.rtl=t.version ORDER BY h.label,h.build"""):
        count=r['layout_cells'] or r['placed_logic']
        cells=f"{count:,}" if count else '—'
        comparison=r['inputs_vs_snapshot']
        if r['compared_inputs'] is not None:
            comparison=(f"{r['changed_inputs']} changed of {r['compared_inputs']} compared"
                        if r['compared_inputs'] else 'No common paths') + f", {r['outside_snapshot']} outside"
        slacks=f"{r['worst_setup_ps']:+.3f} / {r['worst_hold_ps']:+.3f}" if r['worst_setup_ps'] is not None else '—'
        lines.append(f"| {r['label']} | [{r['build']}](../engineering.html#build/{r['build']}) | {r['block']} | {r['stage']} | {comparison} | {cells} | {slacks} |")
    lines+=['','## Changes and review','','| Change | Target | Passed | Failed | Open | Review |','|---|---|---:|---:|---:|---|']
    for r in q('SELECT * FROM eng_review ORDER BY eco'):
        lines.append(f"| [{r['eco']}](../engineering.html#eco/{r['eco']}) | {r['build']} | {r['passed']} | {r['failed']} | {r['pending']} | {r['status']} |")
    attempts=q('SELECT * FROM eng_attempt ORDER BY started')
    sync=sync_probe(attempts)
    lines+=['','## Regression attempts','']
    if sync:
        lines+=[f"**KV-017 failed N30 on synchronized RTL.** The KV260 returned the wrong retry level "
                f"for {sync['n30_failures']} of {sync['seeds']} seeds. The replay matched the simulation "
                "and reproduced the design failure. KV-016 tested a different RTL version.",'']
    lines+=['| Attempt | Target | Outcome | Restoration | Evidence |','|---|---|---|---|---|']
    for r in attempts:
        log=f"[log](../{r['log_path']})" if r['log_path'] else r['notes']
        job={'KV-014':'evidence/eco8/kv260.json','KV-015':'evidence/eco9/kv260.json',
             'KV-016':'evidence/eco10/kv260.json','KV-017':'evidence/eco11/kv260.json'}.get(r['id']) or f"../engineering/records/jobs/{r['id']}/job.json"
        lines.append(f"| [{r['id']}]({job}) | {r['build']} | {r['outcome']} | {r['restored'] or 'No receipt'} | {log} |")
    lines+=['','## Coverage','','The combined directory and plane ran under Verilator with 512 shared seeds. Counts refer to instrumented points. Activation records assertion prerequisites.','']
    for r in q('SELECT * FROM eng_coverage ORDER BY metric'):
        lines.append(f"- {r['metric']} · {r['covered']}/{r['total']} ({r['percent']}%)")
    lines+=['','## Private archive','',
        f"{summary['files']:,} original files in {summary['packages']} archives. {summary['raw']:,} original bytes and {summary['compressed']:,} compressed bytes. See the [original catalog](../engineering/inputs/archive.json), [GDS catalog](../engineering/records/archives/gds-20261231.json), [follow-up catalog](../engineering/records/archives/gds-20261231-followup.json), [corner and RTL catalog](../engineering/records/archives/gds-20261231-pvt.json), [P0 results](../engineering/records/archives/gds-20261231-p0.json), [RX and directory ECOs](../engineering/records/archives/gds-20261231-eco5.json), [FPGA evidence](../engineering/records/archives/gds-20261231-eco5-board.json), [initial routing](../engineering/records/archives/gds-20261231-eco5-channel.json), [revised channel](../engineering/records/archives/gds-20261231-eco6.json), [long routing trials](../engineering/records/archives/gds-20261231-eco6-final.json), [RX board](../engineering/records/archives/gds-20261231-rx-board.json) and [restore procedure](Engineering.md#restore-one-file)."]
    summary=q("SELECT * FROM eng_gds_status ORDER BY kind DESC,build")
    out=io.StringIO()
    cols=[*summary[0],'requirements']
    writer=csv.DictWriter(out,fieldnames=cols,lineterminator='\n')
    writer.writeheader()
    for r in summary:
        reqs=[req for req, in db.execute("SELECT requirement FROM eng_build_scope WHERE build=? ORDER BY requirement",(r['build'],))]
        writer.writerow(dict(r,requirements=' '.join(reqs)))
    parents=io.StringIO()
    attempts=q("""SELECT label,version,files_sha256,netlist_sha256,build,build_sha256,recipe,batch,replay_of,parent,
                   restart_stage,restart_sha256,block,stage,status,buffering,density,cluster,iterations,mapped_cells,
                   std_cells,control,loads,nets,wire_um,overflow,timing_basis,ss_setup_ps,ss_hold_ps,ff_setup_ps,
                   ff_hold_ps,ss_mw,ff_mw,detailed_drc,archive,run_log,guide_odb,guide_def
                   ,(SELECT start_reason FROM eng_parent_lineage l WHERE l.build=h.build) AS start_reason
                   ,(SELECT in_candidate FROM eng_parent_lineage l WHERE l.build=h.build) AS in_candidate
                   ,(SELECT reference_run FROM eng_parent_placement p WHERE p.build=h.build) AS same_netlist_reference
                   ,(SELECT matched_rtl_baseline FROM eng_parent_lineage l WHERE l.build=h.build) AS paired_rtl_baseline
                   FROM eng_parent_history h ORDER BY CAST(substr(h.batch,4) AS INTEGER) DESC,batch DESC,block,arm,label""")
    writer=csv.DictWriter(parents,fieldnames=list(attempts[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(attempts)
    return {ROOT/'wiki/parent-runs.csv':parents.getvalue(),ROOT/'wiki/gds.csv':out.getvalue(),ROOT/'wiki/V10.md':'\n'.join(lines)+'\n'}

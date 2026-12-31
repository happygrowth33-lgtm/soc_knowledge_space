"""Offline release browser and compact wiki index. SQL remains the source for all counts."""
from collections import Counter
from pathlib import Path
import csv
import io
import json
from .advice import rows,cards
from .history import ROOT,catalogs,require,sha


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


def host_probe(attempts):
    """Keep the host-only patch result tied to the tested FPGA image and both prior trials."""
    jobs={r['id']:r for r in attempts}
    job=jobs.get('KV-018')
    if not job:
        return None
    folder=ROOT/'wiki/evidence/eco12'
    result=json.loads((folder/'kv260.json').read_text())
    cases=[json.loads(line) for line in (folder/'seeds.jsonl').read_text().splitlines()]
    recovered=sum(r['recovered'] for r in cases)
    old=sync_probe(attempts)
    reference=jobs.get('KV-016')
    require(old and reference and recovered==old['n30_failures'] and len(cases)==old['seeds']==result['seeds']
            and job['build']==result['build']=='kv260-host' and job['outcome']==result['state']=='pass'
            and job['log_sha256']==result['log_sha256'] and job['restored']==result['restored']
            and job['input_sha256']==result['input_sha256'] not in (old['input_sha256'],reference['input_sha256'])
            and job['proof_sha256']==result['vectors_sha256']==reference['proof_sha256']
            and all(r['observed']==r['required'] and r['recovered']==(r['previous']!=r['observed']) for r in cases),
            'KV-018 board result or per-seed recovery changed')
    return dict(result,recovered=recovered,preserved=len(cases)-recovered)


def sense_probe(db,attempts):
    """Credit the board wrapper only after verifying every listed directory source."""
    job=next((r for r in attempts if r['id']=='KV-019'),None)
    if not job:
        return None
    result=json.loads((ROOT/'wiki/evidence/eco13/kv260.json').read_text())
    require(job['build']==result['build']=='kv260-sense' and job['outcome']==result['state']
            and job['log_sha256']==result['log_sha256'] and job['restored']==result['restored']
            and job['input_sha256']==result['input_sha256'] and job['proof_sha256']==result['vectors_sha256']
            and result['seeds']==512,'KV-019 board receipt changed')
    context,=rows(db,"""SELECT p.archive,b.version,v.label,g.build AS directory,g.version AS source,
                               g.label AS source_label,p.shared_rtl_files,p.planes,p.seeds,p.check_steps,
                               p.directed_cases,p.contended_cases,p.simulated_senses,p.xsim,p.events
                        FROM eng_directory_probe p JOIN eng_fpga_implementation f USING(job,archive)
                        JOIN eng_attempt j ON j.id=f.job JOIN rtl_build b ON b.build=j.build
                        JOIN rtl_version v ON v.id=b.version JOIN eng_directory_status g ON g.build=p.build
                        WHERE j.id='KV-019'""")
    def files(version):
        return dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?',(version,)))
    board=files(context['version'])
    source=files(context['source'])
    require(len(source)==context['shared_rtl_files']==5 and source.items()<board.items(),
            'KV-019 board and directory sources differ')
    require(context['check_steps']==result['check_steps'] and context['seeds']==result['seeds']
            and context['directed_cases']+context['contended_cases']==context['seeds'],
            'KV-019 workload changed')
    image=db.execute("""SELECT path FROM eng_member WHERE archive=? AND sha256=?
                        AND path LIKE '%/out/kv260-hbf-probe.bit.bin' ORDER BY path LIMIT 1""",
                     (context['archive'],job['input_sha256'])).fetchone()
    require(image,'KV-019 image missing from the FPGA archive')
    return dict(result,**context,member=image[0])


def sense_initial(db,attempts):
    """Keep the untested DSP implementation distinct from the board image on the same RTL."""
    initial=rows(db,"""SELECT t.*,b.version,b.configuration,g.digest AS image,m.path AS member
                       FROM eng_fpga_trial t JOIN rtl_build b USING(build) JOIN eng_build g ON g.id=t.build
                       JOIN eng_member m ON m.archive=t.archive AND m.sha256=g.digest
                       WHERE t.build='kv260-sense-dsp' AND m.path LIKE '%/out/kv260-hbf-probe.bit.bin'""")
    if not initial:
        return None
    row,=initial
    summary=json.loads((ROOT/'wiki/evidence/eco13/initial.json').read_text())
    config=json.loads(row.pop('configuration'))
    require(config['board_tested'] is False and config['summary']==summary
            and all(row[k]==summary[k] for k in ('setup_ns','hold_ns','clb_luts','clb_registers','drc','routing_errors'))
            and not any(j['build']==row['build'] for j in attempts),
            'KV-019 initial implementation acquired board credit or changed reports')
    return row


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


def directory_routes(db):
    return rows(db,"""SELECT d.*,r.replay_cases,r.matched,r.failures,r.unknowns,
                             n.predecessor,n.source_archive,n.checkpoint,n.checkpoint_sha256,
                             n.recipe,n.threads,n.end_iteration,n.change_summary
                      FROM eng_directory_status d JOIN (
                        SELECT build,sum(cases) AS replay_cases,sum(cases-failures-unknowns) AS matched,
                               sum(failures) AS failures,sum(unknowns) AS unknowns
                        FROM eng_directory_replay GROUP BY build
                      ) r USING(build)
                      LEFT JOIN eng_directory_restart n USING(build)
                      ORDER BY CASE d.variant WHEN 'host' THEN 1 WHEN 'drive' THEN 2
                               WHEN 'sync' THEN 3 WHEN 'local' THEN 4 ELSE 5 END,d.build""")


def controller_replays(db):
    """Keep the controller workload separate from directed invalidation and physical FPGA trials."""
    return rows(db,"""SELECT build,count(*) AS batches,sum(passed) AS passed,sum(seeds) AS seeds,
                             sum(completed_reads) AS reads,sum(cycles) AS cycles,archive,evidence
                      FROM eng_directory_controller GROUP BY build,archive,evidence ORDER BY build""")


def adapter_streams(db):
    return rows(db,"""SELECT s.*,r.parent,r.restart_stage FROM eng_adapter_stream s
                      JOIN eng_parent_run r USING(build)
                      ORDER BY CAST(substr(s.build,4) AS INTEGER) DESC,
                        CASE r.restart_stage WHEN 'cts' THEN 3 WHEN 'branched' THEN 2
                             WHEN 'placed' THEN 1 ELSE 0 END DESC,s.build DESC""")


def build_history(db,directories):
    """Use final standalone measurements where available. Keep parent estimates in their own view."""
    history=rows(db,"""SELECT h.*,b.configuration,x.variant,x.digest_kind,x.digest,
                              t.compared_inputs,t.changed_inputs,t.outside_snapshot
                       FROM eng_history h JOIN rtl_build b USING(build) JOIN eng_build x ON x.id=b.build
                       LEFT JOIN eng_parent_review t ON h.rtl=t.version ORDER BY h.build""")
    by_build={h['build']:h for h in history}
    for d in directories:
        h=by_build[d['build']]
        require(h['rtl']==d['version'],'Directory build and RTL differ')
        h.update(layout_cells=d['routed_cells'],routed_instances=d['components'],area_um2=d['area_um2'],
                 worst_setup_ps=d['worst_setup_ps'],worst_hold_ps=d['worst_hold_ps'])
        if not d['connected'] or d['route_drc']:
            h['summary_stage']='GDS · failed physical checks · diagnostic only'
    if 'kv260-sense-dsp' in by_build:
        by_build['kv260-sense-dsp']['summary_stage']='FPGA · no board run'
    for a in rows(db,"""SELECT s.build,s.std_cells,count(*) AS corners,min(e.setup_ps) AS setup_ps,
                               min(e.hold_ps) AS hold_ps
                        FROM eng_adapter_stream s JOIN eng_adapter_extraction e USING(build)
                        GROUP BY s.build"""):
        require(a['corners']==2,'Missing an extracted adapter corner')
        by_build[a['build']].update(summary_stage='Standalone GDS',layout_cells=a['std_cells'],
                                    worst_setup_ps=a['setup_ps'],worst_hold_ps=a['hold_ps'])
    return history


def route_movements(db,folder,overlay,contacts):
    """The insertion report includes replacement routes. Count each net only once."""
    if not contacts.get('retired'):
        return None
    record,=rows(db,'SELECT * FROM eng_upper_movement WHERE revision=?',overlay['revision'])
    raw=(folder/'movement.json').read_bytes()
    move=json.loads(raw)
    require(sha(raw)==record['movement_sha256']
            and sha((folder/'diagnosis.json').read_bytes())==record['diagnosis_sha256']
            and all(move[k]==record[k] for k in ('inserted','retired','replaced','unique_gain',
                        'retired_vias','retired_wire_um','removed_sha256','retained_def'))
            and record['unique_gain']==overlay['added']
            and record['inserted']==contacts['inserted']==record['retired']+record['unique_gain']
            and record['retired']==record['replaced']==contacts['retired']==contacts['replaced']==len(move['moves'])
            and move['unchanged']==contacts['retained']
            and all(m['prior']==m['final'] for m in move['moves'].values()),
            'Inconsistent rerouted nets in '+overlay['revision'])
    degrees=Counter(str(len(m['terminals'])) for m in move['moves'].values())
    require(sum(int(k)*n for k,n in degrees.items())==move['retired_endpoints'],
            'Inconsistent rerouted terminals in '+overlay['revision'])
    return dict(record,source=move['source'],degrees=degrees,terminals=move['retired_endpoints'],
                names=sorted(move['moves']))


def upper_overlay(db,revision='ECO10'):
    """Check the selected archive and its actual predecessor, including the ECO8 seed layout."""
    overlay,=rows(db,"""SELECT u.*,a.sha256 AS stored_sha256,b.sha256 AS previous_sha256,
                       coalesce(p.remaining,l.open_per_channel) AS previous_open,p.endpoints AS previous_endpoints
                       FROM eng_upper_revision u
                       JOIN eng_member a ON a.archive=u.archive AND a.path=u.member
                       LEFT JOIN eng_upper_revision p ON p.revision=u.predecessor
                       LEFT JOIN eng_candidate_layout l ON l.revision=u.predecessor
                       JOIN eng_member b ON b.archive=coalesce(p.archive,l.archive)
                         AND b.path=coalesce(p.member,l.member) WHERE u.revision=?""",revision)
    folder=ROOT/'wiki/evidence'/revision.lower()
    layout,contacts,readback=[json.loads((folder/(name+'.json')).read_text())
                              for name in ('assembly','contacts','independent')]
    movement=route_movements(db,folder,overlay,contacts)
    inserted=movement['inserted'] if movement else overlay['added']
    interfaces=dict(db.execute('SELECT interface,added FROM eng_upper_pair WHERE revision=?',(revision,)))
    gross=contacts['new_by_interface']
    require(overlay['base']==overlay['previous_sha256']==layout['base']
            and overlay['sha256']==overlay['stored_sha256']==layout['sha256']==readback['sha256']
            and readback['status']=='pass' and readback['unresolved']==0
            and overlay['member']=='delivery/'+layout['file']
            and overlay['channels']==layout['channels']==readback['channels']
            and overlay['drawn']==layout['drawn']==contacts['nets']==readback['upper_drawn']
            and overlay['endpoints']==contacts['pins']
            and overlay['added_vias']==readback['overlay_vias']
            and overlay['remaining']==layout['remaining']==contacts['open_per_channel']==readback['upper_open']
            and overlay['added']==layout['added']==contacts['new']==sum(interfaces.values())
            and inserted==layout.get('inserted',layout['added'])==sum(gross.values())
            and all(0<n<=gross.get(k,0) for k,n in interfaces.items())
            and overlay['drawn']==contacts['retained']+inserted
            and layout['remaining']+layout['added']==overlay['previous_open']
            and layout['drawn']+layout['remaining']==overlay['total']==layout['upper_nets']
            and not layout['fully_routed'] and not layout['signoff'],'Inconsistent upper wiring summary')
    pending={}
    if revision!='ECO10':
        residual=json.loads((folder/'residual.json').read_text())
        pending=residual['groups']
        require(residual['sha256']==layout['def_sha256']
                and residual['remaining']==layout['remaining']==sum(pending.values()),
                'Mismatched open nets in '+revision)
    degrees=contacts.get('new_by_degree',{}).copy()
    methods=contacts.get('methods',{})
    if movement:
        for key,n in movement['degrees'].items():
            require(degrees.get(key,0)>=n,'More replacements than routes in '+revision)
            degrees[key]-=n
    if degrees:
        require(sum(degrees.values())==overlay['added']
                and sum(int(k)*n for k,n in degrees.items())==contacts['landed']-(movement['terminals'] if movement else 0)
                    ==overlay['endpoints']-overlay['previous_endpoints'],
                'Mismatched terminal counts in '+revision)
    if methods:
        require(sum(methods.values())==inserted,'Mismatched routing methods in '+revision)
    return dict(overlay,pending=pending,interfaces=interfaces,degrees=degrees,methods=methods,
                retained=contacts['retained'],inserted=inserted,movement=movement,
                pins=readback['pins'],abstract_types=readback['abstract_types'])


def upper_history(db):
    revisions=db.execute("""SELECT revision FROM eng_upper_revision
                            ORDER BY CAST(substr(revision,4) AS INTEGER) DESC""")
    return [upper_overlay(db,revision) for revision, in revisions]


def data(db):
    q=lambda s:rows(db,s)
    attempts=q('SELECT * FROM eng_attempt ORDER BY started DESC')
    overlays=upper_history(db)
    directories=directory_routes(db)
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
        upperOverlay=overlays[0],
        earlierUppers=overlays[1:],
        directoryRoutes=directories,
        directoryReplay=q('SELECT * FROM eng_directory_replay ORDER BY build,scenario'),
        directoryController=controller_replays(db),
        directoryProofs=q('SELECT * FROM eng_directory_equivalence ORDER BY build'),
        directoryPaths=q('SELECT * FROM eng_directory_input_path ORDER BY build,port_group,corner DESC'),
        directoryCorners=q('SELECT * FROM eng_directory_corner ORDER BY build,period_ps,corner DESC'),
        parentSynthesis=parent_synthesis(db),
        adapterExtraction=q("""SELECT e.*,p.power_warning,p.activity FROM eng_adapter_extraction e
                               LEFT JOIN eng_parent_power_report p ON p.build=e.build AND p.corner=e.corner
                               AND p.stage='extracted' ORDER BY e.build,e.corner DESC"""),
        adapterStreams=adapter_streams(db),
        adapterTaps=q('SELECT * FROM eng_adapter_tap ORDER BY build'),
        adapterRules=q('SELECT * FROM eng_adapter_rule ORDER BY build,markers DESC,rule'),
        adapterTrees=q('SELECT * FROM eng_adapter_tree ORDER BY build,sinks DESC,net'),
        adapterHolds=q('SELECT * FROM eng_adapter_hold ORDER BY build'),
        adapterPaths=q('SELECT * FROM eng_adapter_path ORDER BY experiment,corner DESC,build'),
        adapterProofs=q('SELECT c.* FROM eng_parent_connectivity c JOIN eng_adapter_stream s USING(build) ORDER BY c.build'),
        checkoutReview=q("SELECT * FROM eng_parent_checkout_review ORDER BY label,capture,path"),
        checkoutSummary=q("""SELECT s.*,c.paths FROM eng_parent_checkout_summary s JOIN
                             (SELECT capture,count(*) AS paths FROM eng_parent_checkout_file GROUP BY capture) c
                             USING(capture) ORDER BY s.observed DESC,s.capture,s.label"""),
        fpgaImpl=q('SELECT * FROM eng_fpga_implementation ORDER BY job'),
        physicalChanges=q('SELECT * FROM eng_parent_physical_delta ORDER BY build'),
        physicalRepairs=q("""SELECT r.*,c.signals,c.terminals,c.endpoints_sha256 FROM eng_parent_repair r
                             JOIN eng_parent_connectivity c USING(build) ORDER BY build"""),
        spreadRuns=q('SELECT * FROM eng_parent_spread ORDER BY build'),
        macroTiming=q('SELECT * FROM eng_parent_macro_timing ORDER BY build,master'),
        displacement=q('SELECT * FROM eng_parent_displacement ORDER BY build,stage'),
        parentReview=q('SELECT * FROM eng_parent_review ORDER BY version'),
        parentRuns=q("""SELECT h.*,l.start_reason,l.in_candidate,l.matched_rtl_baseline,
                              r.reference_run,r.same_rtl,r.same_netlist
                       FROM eng_parent_history h JOIN eng_parent_lineage l USING(build)
                       LEFT JOIN eng_parent_rerun r USING(build)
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
        hostProbe=host_probe(attempts),
        senseProbe=sense_probe(db,attempts),
        senseInitial=sense_initial(db,attempts),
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
        history=build_history(db,directories),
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
        '[All builds](build-history.csv) · [Column guide](BuildHistory.md) · [RTL comparison](VersionAudit.md) · '
        '[KV-019](RetryECO13.md) · [Directory arbitration](DirectoryECO13.md) · [ECO19 wiring](ChannelECO19.md)','',
        '[ECO12 parent P&R](ParentECO12.md) · [ECO12 channel and GDS](ChannelECO12.md) · [Directory layouts](DirectoryECO12.md) · [Adapter taps and routing](AdapterECO12.md) · [KV-018 host retry patch](RetryECO12.md)','',
        '[ECO11 parent P&R](ParentECO11.md) · [ECO11 channel and GDS](ChannelECO11.md) · [Synchronized and local synthesis](SynthesisECO11.md) · [Read and write regressions](RegressionECO11.md) · [KV-017 retry failure](RetryECO11.md)','',
        '[ECO10 parent P&R and upper wiring](ParentECO10.md) · [KV-016 host retry](RetryECO10.md) · [Why P&R ran again](ParentECO9.md) · [ECO8 source and run comparison](ParentECO8.md) · [Open the offline release dashboard](../engineering.html) · [Directory and board evidence](DirectoryECO.md) · [Previous channel results](ChannelECO.md) · [P0 history](P0.md) · [Previous timing screen](Retiming.md) · [Earlier die](Closure.md) · [First GDS run](GDS.md) · [Operating guide](Engineering.md) · [SQL queries](../db/engineering_queries.sql)','']
    overlay,*prior=upper_history(db)
    if overlay:
        revision=overlay['revision']
        lines+=['## Current partial GDS','',
            f"[{revision} upper wiring](Channel{revision}.md) connects {overlay['added']:,} previously open nets per channel on the {overlay['predecessor']} base. "
            f"Each of the {overlay['channels']} channels has {overlay['drawn']:,} drawn and "
            f"{overlay['remaining']:,} open upper nets out of {overlay['total']:,}. Read and data remain at CTS. "
            f"[Restore the partial GDS](../engineering.html#archive/{overlay['archive']}) · "
            f"[Inspect the independent readback](evidence/{revision.lower()}/independent.json)",'']
        lines+=['Earlier partial GDS files · '+' · '.join(
            f"[{r['revision']}](../engineering.html#archive/{r['archive']})" for r in prior),'']
        if any(r['movement'] for r in (overlay,*prior)):
            lines+=['## Upper wiring changes per channel','',
                    'Inserted routes include replacements. A replacement keeps the same endpoints and counts once in the drawn total. Only newly connected nets reduce the open count.','',
                    '| Revision | Previously drawn | Unchanged routes | Retired and replaced | Inserted routes | Newly connected | Drawn | Open |',
                    '|---|---:|---:|---:|---:|---:|---:|---:|']
            for r in (overlay,*prior):
                movement=r['movement']
                proof='movement' if movement else 'contacts'
                replaced=movement['replaced'] if movement else 0
                lines.append(f"| [{r['revision']}](evidence/{r['revision'].lower()}/{proof}.json) "
                             f"| {r['drawn']-r['added']:,} | {r['retained']:,} | {replaced:,} "
                             f"| {r['inserted']:,} | {r['added']:,} | {r['drawn']:,} | {r['remaining']:,} |")
            lines.append('')
    selected=q("""SELECT label,matched,changed,unobserved,external FROM eng_parent_checkout_summary
                  WHERE selected_parent=1 AND capture='ECO12-full' ORDER BY label""")
    if selected:
        lines+=['## Current GDS inputs and local RTL','',
                'The [ECO12-full audit](VersionAudit.md) compares the listed RTL inputs of each selected parent '
                'with the [extended local checkout](evidence/eco12/extended.json). External files are tracked separately.','',
                '| Selected version | Matched RTL | Changed RTL | Unobserved | External |',
                '|---|---:|---:|---:|---:|']
        for r in selected:
            lines.append(f"| [{r['label']}](../engineering.html#rtl/{r['label']}) | {r['matched']} | "
                         f"{r['changed']} | {r['unobserved']} | {r['external']} |")
        lines.append('')
    tracked=q("SELECT count(*) AS runs,count(DISTINCT version) AS versions FROM eng_parent_history")[0]
    reruns=q("""SELECT count(*) AS total,sum(same_rtl AND same_netlist) AS reused,
                       count(restart_stage) AS restarted FROM eng_parent_rerun WHERE batch='eco12'""")[0]
    if reruns['total']:
        lines+=['## Why P&R ran again','',
                f"The [parent run history](parent-runs.csv) covers {tracked['runs']} P&R attempts across "
                f"{tracked['versions']} RTL versions. "
                f"Of {reruns['total']} [ECO12 parent comparisons](ParentECO12.md), "
                f"{reruns['reused']} reused the reference RTL and mapped netlist. "
                f"{reruns['restarted']} resumed a saved checkpoint. Each build records the physical recipe, "
                'reference build and measured change. Only the listed source checkpoints feed the partial die.','']
    directories=directory_routes(db)
    lines+=['The [ECO12 directory layouts](DirectoryECO12.md) and [ECO13 selector](DirectoryECO13.md) are standalone trials. The 900 ps target must '
            'hold at both corners. The 3000 ps screen uses the same routed wires and leaves the target unchanged. '
            'Gate replay checks the routed netlist in simulation.','',
            '| Directory build | Gate matches | Unknowns | Timing at 900 ps | Router DRC | Independent deck markers | GDS |',
            '|---|---:|---:|---|---:|---:|---|']
    for r in directories:
        timing=r['timing'] if r['connected'] and not r['route_drc'] else 'Physical checks failed · diagnostic only'
        lines.append(f"| [{r['build']}](../engineering.html#build/{r['build']}) | {r['matched']}/{r['replay_cases']} "
                     f"| {r['unknowns']} | {timing} | {r['route_drc']} | {r['markers']:,} "
                     f"| [Restore](../engineering.html#archive/{r['archive']}) |")
    lines.append('')
    for r in directories:
        if r['predecessor']:
            lines+=[f"`{r['build']}` resumed `{r['predecessor']}` at `{r['checkpoint']}` on the same RTL. "
                    +r['change_summary'],'']
    for proof in q('SELECT * FROM eng_directory_equivalence ORDER BY build'):
        lines+=[f"[{proof['build']}](DirectoryECO13.md) changed the directory selector from `{proof['previous']}`. "
                f"The proof covers one selector transition with {proof['selector_inputs']} input bits. "
                f"RTL simulation passed {proof['directed_cases']} directed cases and "
                f"{proof['controller_reads']:,} controller-managed reads across {proof['controller_seeds']} seeds. "
                'These checks cover logic only. The gate replay and physical checks use separate results.','']
    for c in controller_replays(db):
        lines+=[f"Separate zero-delay controller simulation on `{c['build']}` passed "
                f"{c['passed']}/8 batches, with {c['reads']:,} completed reads over {c['seeds']} seeds. "
                "This workload adds no FPGA or timing coverage.",'']
    for adapter in adapter_streams(db):
        revision=adapter['build'].split('-')[0].upper()
        lines+=[f"The [standalone {adapter['build']}](Adapter{revision}.md) remains outside the partial die. "
                f"OpenROAD reported {adapter['router_drc']} router DRC markers. "
                f"The independent deck flagged {adapter['violations']:,} items, including "
                f"{adapter['wire_markers']:,} wire markers. "
                f'Signoff remains open. [Restore the adapter GDS](../engineering.html#archive/{adapter["archive"]})','']
    lines+=[
        'The version identifies the listed source bytes. The build adds a recipe and artifact. Each attempt has its own outcome. The original IP decisions remain independent. GDS counts exclude fillers and taps. Standalone adapter rows show final standard cells and extracted slack. Global routing counts show placed logic after CTS. Slack for those rows is estimated. The snapshot comparison covers shared file paths. A file outside the snapshot can still be verified against its archived build inputs.','',
        '## Implementations','','| RTL | Build | Block | Stage | Inputs vs captured commit | Cell count | Setup / hold (ps) |',
        '|---|---|---|---|---|---:|---|']
    for r in sorted(build_history(db,directories),key=lambda row:(row['label'],row['build'])):
        count=r['layout_cells'] or r['placed_logic']
        cells=f"{count:,}" if count else '—'
        comparison=r['inputs_vs_snapshot']
        if r['compared_inputs'] is not None:
            comparison=(f"{r['changed_inputs']} changed of {r['compared_inputs']} compared"
                        if r['compared_inputs'] else 'No common paths') + f", {r['outside_snapshot']} outside"
        slacks=f"{r['worst_setup_ps']:+.3f} / {r['worst_hold_ps']:+.3f}" if r['worst_setup_ps'] is not None else '—'
        stage=r.get('summary_stage',r['stage'])
        lines.append(f"| {r['label']} | [{r['build']}](../engineering.html#build/{r['build']}) | {r['block']} | {stage} | {comparison} | {cells} | {slacks} |")
    lines+=['','## Changes and review','','| Change | Target | Passed | Failed | Open | Review |','|---|---|---:|---:|---:|---|']
    for r in q('SELECT * FROM eng_review ORDER BY eco'):
        lines.append(f"| [{r['eco']}](../engineering.html#eco/{r['eco']}) | {r['build']} | {r['passed']} | {r['failed']} | {r['pending']} | {r['status']} |")
    attempts=q('SELECT * FROM eng_attempt ORDER BY started')
    sync=sync_probe(attempts)
    host=host_probe(attempts)
    sense=sense_probe(db,attempts)
    initial=sense_initial(db,attempts)
    lines+=['','## Regression attempts','']
    if sense:
        lines+=[f"**[KV-019 · {sense['planes']}-plane directory](RetryECO13.md) · {sense['state']}**. "
                f"The [board image](../engineering.html#build/{sense['build']}) used the five RTL files from "
                f"[{sense['directory']}](../engineering.html#build/{sense['directory']}) with its own FPGA wrapper. "
                f"The board returned {sense['seeds']} signatures, covering {sense['directed_cases']} directed "
                f"and {sense['contended_cases']} contended cases. The {sense['simulated_senses']:,} raw sense events "
                'come from simulation. ASIC timing and full-channel verification remain open.','']
    if initial:
        lines+=[f"[The initial DSP implementation](evidence/eco13/initial.json) produced "
                f"{initial['drc']} DRC warnings. This image did not run on the board. "
                f"[Open the separate build](../engineering.html#build/{initial['build']}).",'']
    if host:
        lines+=[f"**[KV-018 passed on the patched host retry plane](RetryECO12.md).** The KV260 matched "
                f"the KV-016 reference on all {host['seeds']} seeds, correcting {host['recovered']} KV-017 "
                f"responses and preserving the other {host['preserved']}. Device retry, data freshness "
                "and full-channel behavior remain open.",'']
    if sync:
        lines+=[f"**KV-017 failed N30 on synchronized RTL.** The KV260 returned the wrong retry level "
                f"for {sync['n30_failures']} of {sync['seeds']} seeds. The replay matched the simulation "
                "and reproduced the design failure. KV-016 tested a different RTL version.",'']
    lines+=['| Attempt | Target | Outcome | Restoration | Evidence |','|---|---|---|---|---|']
    for r in attempts:
        log=f"[log](../{r['log_path']})" if r['log_path'] else r['notes']
        job={'KV-014':'evidence/eco8/kv260.json','KV-015':'evidence/eco9/kv260.json',
             'KV-016':'evidence/eco10/kv260.json','KV-017':'evidence/eco11/kv260.json',
             'KV-018':'evidence/eco12/kv260.json','KV-019':'evidence/eco13/kv260.json'}.get(r['id']) or f"../engineering/records/jobs/{r['id']}/job.json"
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
    review=io.StringIO()
    history=q("SELECT * FROM eng_build_review ORDER BY block,label,build")
    require(len(history)==len({r['build'] for r in history})==db.execute('SELECT count(*) FROM rtl_build').fetchone()[0],
            'Expected one review record per build')
    writer=csv.DictWriter(review,fieldnames=list(history[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(history)
    return {ROOT/'wiki/parent-runs.csv':parents.getvalue(),ROOT/'wiki/gds.csv':out.getvalue(),
            ROOT/'wiki/build-history.csv':review.getvalue(),ROOT/'wiki/V10.md':'\n'.join(lines)+'\n'}

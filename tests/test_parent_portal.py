"""Keep the partial upper wiring, its source checkpoints and probe evidence distinct."""
import json
import sqlite3
import unittest
from unittest.mock import patch

from tools.engineering import portal


class ParentPortalTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((portal.ROOT/'db/soc.sqlite').as_uri()+'?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_matching_replay_cannot_promote_a_failed_design(self):
        receipt=json.loads((portal.ROOT/'wiki/evidence/eco11/kv260.json').read_text())
        job=dict(id='KV-017',build=receipt['build'],log_sha256=receipt['log_sha256'],
                 restored=receipt['restored'],outcome=receipt['design_state'])
        self.assertEqual(portal.sync_probe([job])['design_state'],'failed')
        self.assertEqual(receipt['state'],'pass')
        self.assertIsNone(portal.sync_probe([]))
        for change in (dict(outcome=receipt['state']),dict(log_sha256='0'*64),dict(build='kv260-retry')):
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'KV-017 design failure'):
                portal.sync_probe([dict(job,**change)])

    def test_retry_isolation_keeps_read_checks_separate_from_board_runs(self):
        data=portal.data(self.db)
        runs=data['retryIsolation']
        self.assertEqual([r['variant'] for r in runs],['sdd','host','internal','both','localplane'])
        self.assertEqual({r['archive'] for r in runs},{'gds-eco11-isolation'})
        self.assertTrue(all(r['simulation_only'] and r['reference_job']=='KV-016' for r in runs))
        self.assertEqual({r['passed']+r['failed'] for r in runs},{30})
        self.assertEqual({r['seeds'] for r in runs},{512})
        self.assertEqual([r['mismatches'] for r in runs],[192,0,192,0,0])
        planes={(f['version'],f['sha256']) for f in data['files'] if f['path']=='rtl/hbf/hbf_rd_plane.sv'}
        self.assertTrue({(r['version'],r['plane_sha256']) for r in runs} <= planes)
        self.assertTrue({r['attempt'] for r in runs}.isdisjoint(a['id'] for a in data['attempts']))
        self.assertTrue({r['version'] for r in runs}.isdisjoint(
            h['rtl'] for h in data['history'] if h['stage']=='FPGA'))

    def test_latest_layout_uses_the_previous_partial_gds(self):
        history=portal.upper_history(self.db)
        self.assertEqual([r['revision'] for r in history[-3:]],['ECO12','ECO11','ECO10'])
        for latest,previous in zip(history,history[1:]):
            self.assertEqual(latest['base'],previous['sha256'])
            self.assertEqual(latest['predecessor'],previous['revision'])
            self.assertEqual(latest['added']+latest['remaining'],previous['remaining'])
            self.assertEqual(sum(latest['pending'].values()),latest['remaining'])
            self.assertEqual(latest['drawn']-latest['added'],previous['drawn'])
            self.assertNotEqual(latest['archive'],previous['archive'])
            if latest['revision']=='ECO13':
                self.assertEqual(latest['endpoints']-previous['endpoints'],3*latest['added'])
            if latest['degrees']:
                self.assertEqual(sum(latest['degrees'].values()),latest['added'])
                self.assertEqual(sum(int(k)*n for k,n in latest['degrees'].items()),
                                 latest['endpoints']-previous['endpoints'])

    def test_replacement_routes_do_not_receive_new_connection_credit(self):
        revisions={r['revision']:r for r in portal.upper_history(self.db)}
        self.assertIsNone(revisions['ECO14']['movement'])
        self.assertIsNotNone(revisions['ECO15']['movement'])
        for current in revisions.values():
            move=current['movement']
            if not move:
                continue
            previous=revisions[current['predecessor']]
            self.assertEqual(current['retained']+move['retired'],previous['drawn'])
            self.assertEqual(current['retained']+current['inserted'],current['drawn'])
            self.assertEqual(current['inserted'],sum(current['methods'].values()))
            self.assertEqual(current['inserted']-move['replaced'],sum(current['interfaces'].values()))
            self.assertEqual(previous['remaining']-current['remaining'],move['unique_gain'])
            self.assertEqual(move['retired'],len(move['names']))
            folder=portal.ROOT/'wiki/evidence'/current['revision'].lower()
            contacts=json.loads((folder/'contacts.json').read_text())
            self.assertEqual(current['endpoints']-previous['endpoints'],contacts['landed']-move['terminals'])
            incorrect=dict(current,added=current['inserted'])
            with self.assertRaisesRegex(ValueError,'Inconsistent rerouted nets'):
                portal.route_movements(self.db,folder,incorrect,contacts)

    def test_kv018_preserves_original_board_failure(self):
        jobs=portal.rows(self.db,"SELECT * FROM eng_attempt WHERE id IN ('KV-016','KV-017','KV-018')")
        host=portal.host_probe(jobs)
        self.assertEqual((host['state'],host['recovered'],host['preserved']),('pass',192,320))
        self.assertEqual(portal.sync_probe(jobs)['design_state'],'failed')
        self.assertEqual({r[0] for r in self.db.execute(
            'SELECT requirement FROM eng_build_scope WHERE build=?',(host['build'],))},
            {'nand/N30','need/retry'})
        for field in ('input_sha256','log_sha256','proof_sha256'):
            altered=[dict(j,**{field:'0'*64}) if j['id']=='KV-018' else j for j in jobs]
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'KV-018'):
                portal.host_probe(altered)

    def test_extended_checkout_keeps_local_drift_separate_from_selected_layouts(self):
        data=portal.data(self.db)
        records=[r for r in data['checkoutSummary'] if r['capture']=='ECO12-full']
        self.assertEqual({r['paths'] for r in records},{43})
        parents={r['label']:r for r in records if r['selected_parent']}
        self.assertEqual(set(parents),{r['label'] for r in data['candidateParents']})
        self.assertEqual({label:r['changed'] for label,r in parents.items()},
                         {'eco7-adapter':0,'eco8-read':0,'eco8-data':1})
        self.assertTrue(all(not r['unobserved'] and r['linked_sha256'] for r in parents.values()))
        self.assertEqual(parents['eco8-data']['source_status'],'different')
        self.assertEqual({r['path'] for r in data['checkoutReview'] if r['capture']=='ECO12-full'
                          and r['label']=='eco8-data' and r['comparison']=='changed'},{'rtl/hbf/hbf_wr_pln.sv'})

    def test_directory_probe_is_a_separate_fpga_implementation(self):
        data=portal.data(self.db)
        run=data['senseProbe']
        self.assertEqual((run['build'],run['directory']),('kv260-sense','eco13-dir-sense'))
        self.assertEqual((run['shared_rtl_files'],run['planes'],run['seeds'],run['check_steps']),(5,32,512,32768))
        self.assertEqual((run['directed_cases'],run['contended_cases']),(128,384))
        self.assertNotEqual(run['version'],run['source'])
        self.assertNotEqual(run['input_sha256'],data['hostProbe']['input_sha256'])
        initial=data['senseInitial']
        self.assertEqual(initial['version'],run['version'])
        self.assertNotEqual(initial['image'],run['input_sha256'])
        self.assertEqual(initial['drc'],3)
        self.assertNotIn(initial['build'],{j['build'] for j in data['attempts']})
        with self.assertRaisesRegex(ValueError,'initial implementation'):
            portal.sense_initial(self.db,[dict(build=initial['build'])])
        self.assertEqual({r['requirement'] for r in data['scope'] if r['build']==run['build']},
                         {'nand/N30','need/retry'})
        jobs=data['attempts']
        self.assertIsNone(portal.sense_probe(self.db,[j for j in jobs if j['id']!='KV-019']))
        for field in ('input_sha256','proof_sha256','log_sha256'):
            changed=[dict(j,**{field:'0'*64}) if j['id']=='KV-019' else j for j in jobs]
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'KV-019'):
                portal.sense_probe(self.db,changed)

    def test_directory_summaries_use_target_period_and_exclude_fillers_and_taps(self):
        data=portal.data(self.db)
        layouts=data['directoryRoutes']
        prior=[d for d in layouts if d['build'].startswith('eco12-')]
        self.assertEqual([d['build'] for d in prior],
                         ['eco12-dir-host','eco12-dir-drive','eco12-dir-sync','eco12-dir-local'])
        host,drive,sync,local=prior
        self.assertEqual((host['matched'],sync['matched']),(128,64))
        self.assertEqual(drive['predecessor'],host['build'])
        self.assertEqual(drive['source_archive'],host['archive'])
        self.assertEqual(drive['version'],host['version'])
        self.assertEqual(drive['mapped_sha256'],host['mapped_sha256'])
        self.assertNotEqual(drive['gds_sha256'],host['gds_sha256'])
        self.assertFalse(local['connected'])
        self.assertGreater(local['route_drc'],0)
        for layout in layouts:
            key=layout['build']
            build=next(b for b in data['history'] if b['build']==key)
            self.assertEqual(build['layout_cells'],layout['components']-layout['fillers']-layout['taps'])
            if not layout['connected'] or layout['route_drc']:
                self.assertIn('diagnostic only',build['summary_stage'])
            corners=[c for c in data['directoryCorners'] if c['build']==key]
            self.assertEqual({(c['corner'],c['period_ps']) for c in corners},
                             {(x,y) for x in ('SS','FF') for y in (900,3000)})
            for metric in ('setup_ps','hold_ps'):
                self.assertEqual(build['worst_'+metric],min(c[metric] for c in corners if c['period_ps']==900))
            replay=[r for r in data['directoryReplay'] if r['build']==key]
            self.assertEqual(sum(r['cases'] for r in replay),128)
            self.assertEqual(layout['matched'],sum(r['cases']-r['failures']-r['unknowns'] for r in replay))
            self.assertTrue(all(r['unknowns']+r['failures']<=r['cases'] for r in replay))
        previous=[c for c in data['directoryController'] if c['build'].startswith('eco12-')]
        self.assertEqual({c['build'] for c in previous},{host['build'],sync['build']})
        for c in previous:
            self.assertEqual((c['passed'],c['batches'],c['seeds'],c['reads'],c['cycles']),
                             (8,8,512,32768,169677))
            self.assertNotIn(c['build'],{j['build'] for j in data['attempts']})

    def test_selector_proof_is_scoped_to_the_changed_directory(self):
        data=portal.data(self.db)
        layouts={r['build']:r for r in data['directoryRoutes']}
        proof=next(r for r in data['directoryProofs'] if r['build']=='eco13-dir-sense')
        build=layouts[proof['build']]
        previous=layouts[proof['previous']]
        self.assertEqual(previous['build'],'eco12-dir-host')
        self.assertEqual(build['label'],'eco13-directory-sense')
        self.assertNotEqual(previous['version'],build['version'])
        self.assertNotEqual(previous['mapped_sha256'],build['mapped_sha256'])
        def rtl(layout):
            return {f['path']:f['sha256'] for f in data['files'] if f['version']==layout['version']}
        old,new=rtl(previous),rtl(build)
        self.assertEqual({k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)},
                         {'rtl/hbf/hbf_rd_dir.sv'})
        self.assertEqual((proof['selector_inputs'],proof['directed_cases']),(98,128))
        self.assertEqual((proof['controller_seeds'],proof['controller_reads']),(512,32768))
        self.assertNotIn(build['build'],{j['build'] for j in data['attempts']})
        expected={'np_idle','np_idle[7]','np_data','lr_void','wr_busy'}
        for layout in (previous,build):
            self.assertEqual({(p['port_group'],p['corner']) for p in data['directoryPaths'] if p['build']==layout['build']},
                             {(group,corner) for group in expected for corner in ('SS','FF')})
        gate=next(c for c in data['directoryController'] if c['build']==build['build'])
        self.assertEqual((gate['passed'],gate['batches'],gate['seeds'],gate['cycles']),
                         (8,8,proof['controller_seeds'],proof['controller_cycles']))

    def test_parent_restarts_and_fresh_placements_reuse_their_own_mapped_inputs(self):
        data=portal.data(self.db)
        runs={r['build']:r for r in data['parentRuns']}
        repairs={r['build']:r for r in data['physicalRepairs']}
        evidence=json.loads((portal.ROOT/'wiki/evidence/eco12/runs.json').read_text())
        evidence.extend(json.loads((portal.ROOT/'wiki/evidence/eco12/spread/runs.json').read_text()))
        for case in evidence:
            key=case['id']
            run=runs[key]
            reference=runs[run['reference_run']]
            self.assertEqual((run['parent'],run['restart_stage']),(case['parent'],case['parent_stage']))
            self.assertTrue(run['same_rtl'] and run['same_netlist'])
            for field in ('version','netlist_sha256'):
                self.assertEqual(run[field],reference[field])
            if run['arm']=='libaware':
                self.assertEqual({m['master'] for m in data['macroTiming'] if m['build']==key},
                                 set(case['libraries']))
                self.assertIsNone(run['parent'])
            if run['arm']=='resize':
                self.assertEqual(repairs[key]['stage'],'resized')
                self.assertGreater(repairs[key]['changed_cells'],0)
                self.assertEqual(run['restart_stage'],'branched')
            if run['arm']=='spread':
                self.assertNotEqual(run['reference_run'],run['parent'])
                self.assertEqual(repairs[key]['endpoints_sha256'],repairs[run['reference_run']]['endpoints_sha256'])
                spread=next(r for r in data['spreadRuns'] if r['build']==key)
                self.assertEqual(spread['moved'],case['spread']['moved'])
        for run in runs.values():
            if run['batch']=='eco12' and run['arm']=='negotiate':
                self.assertEqual(run['restart_stage'],'cts')
                self.assertEqual(run['std_cells'],runs[run['parent']]['std_cells'])
                self.assertTrue(run['same_rtl'] and run['same_netlist'])
                self.assertGreater(run['iterations'],0)
                self.assertNotIn(run['build'],repairs)

    def test_adapter_summary_uses_extracted_timing_and_keeps_control_paths_separate(self):
        data=portal.data(self.db)
        builds={r['build']:r for r in data['history']}
        self.assertIn('eco12-adapter-tree',{r['build'] for r in data['adapterProofs']})
        for stream in data['adapterStreams']:
            key=stream['build']
            summary=builds[key]
            self.assertEqual(summary['summary_stage'],'Standalone GDS')
            self.assertEqual(summary['layout_cells'],stream['std_cells'])
            measurements=[r for r in data['adapterExtraction'] if r['build']==key]
            self.assertEqual({r['corner'] for r in measurements},{'SS','FF'})
            for metric in ('setup_ps','hold_ps'):
                self.assertEqual(summary['worst_'+metric],min(r[metric] for r in measurements))
        for proof in data['adapterProofs']:
            key=proof['build']
            tree=next(t for t in data['adapterTaps'] if t['build']==key)
            self.assertEqual(builds[key]['rtl'],builds[tree['baseline']]['rtl'])
            nets=[r for r in data['adapterTrees'] if r['build']==key]
            self.assertEqual(sum(n['buffers'] for n in nets),proof['buffers'])
            paths=[r for r in data['adapterPaths'] if r['experiment']==key]
            self.assertEqual({(r['build'],r['corner']) for r in paths},
                             {(b,c) for b in (key,tree['baseline']) for c in ('SS','FF')})
        self.assertIn('eco12-adapter-hold',{h['build'] for h in data['adapterHolds']})
        for hold in data['adapterHolds']:
            current=next(r for r in data['adapterStreams'] if r['build']==hold['build'])
            self.assertEqual((current['parent'],current['restart_stage']),(hold['baseline'],'cts'))
            self.assertEqual(builds[hold['build']]['rtl'],builds[hold['baseline']]['rtl'])
            self.assertFalse(any(r['build']==hold['build'] for r in data['adapterTrees']))

    def test_synchronized_and_local_synthesis_use_matching_targets(self):
        mappings={r['build']:r for r in portal.parent_synthesis(self.db)}
        for target in ('read','data','adapter','directory','plane0','plane1','rtl-adapter'):
            prefix='eco11-map-'+('rtl-' if target.startswith('rtl-') else '')
            cut=target.split('-')[-1]
            pair=mappings[prefix+'sdd-'+cut]
            self.assertEqual(pair['local_build'],prefix+'worktree-'+cut)
            local=mappings[pair['local_build']]
            self.assertEqual((local['period_ps'],local['block']),(pair['period_ps'],pair['block']))
        self.assertEqual(mappings['eco11-map-sdd-read']['label'],'eco7-read')
        self.assertEqual(mappings['eco11-map-worktree-read']['label'],'eco8-read')

    def test_overlay_requires_the_same_stream_and_base(self):
        report = portal.upper_overlay(self.db)
        self.assertEqual(report['remaining'] + report['added'],report['previous_open'])
        self.assertEqual(report['added'], sum(report['interfaces'].values()))
        self.assertEqual(report['drawn'] + report['remaining'], report['total'])
        self.assertEqual(report['member'],'delivery/hbf_base_die_ECO10_partial.gds.gz')
        for key in ('stored_sha256','previous_sha256'):
            altered=dict(report,**{key:'0'*64})
            with self.subTest(key=key),patch.object(portal,'rows',return_value=[altered]):
                with self.assertRaisesRegex(ValueError, 'Inconsistent upper wiring'):
                    portal.upper_overlay(self.db)

    def test_run_order_and_receipt_links(self):
        data = portal.data(self.db)
        runs = data['parentRuns']
        batches = [int(r['batch'][3:]) if r['batch'].startswith('eco') else 0 for r in runs]
        self.assertEqual(batches, sorted(batches,reverse=True))
        expected = json.loads((portal.ROOT/'wiki/evidence/eco10/runs.json').read_text())
        self.assertEqual({r['build'] for r in runs if r['batch']=='eco10'}, {r['id'] for r in expected})
        latest = json.loads((portal.ROOT/'wiki/evidence/eco11/runs.json').read_text())
        self.assertEqual({r['build'] for r in runs if r['batch']=='eco11'}, {r['id'] for r in latest})
        planner={r['capture']:r for r in data['checkoutReview']
                 if r['label']=='eco8-data' and r['path']=='rtl/hbf/hbf_wr_pln.sv'}
        self.assertEqual(planner['ECO10']['comparison'],'same')
        self.assertEqual(planner['ECO11']['comparison'],'changed')
        self.assertEqual(planner['ECO11']['observed_sha256'],planner['ECO12']['observed_sha256'])
        self.assertNotEqual(planner['ECO11']['observed_sha256'],planner['SDD-adbdae87']['observed_sha256'])
        overlay = data['upperOverlay']
        self.assertNotEqual(overlay['sha256'],data['candidateLayout']['sha256'])
        self.assertEqual({x['revision'] for x in data['candidateParents']}, {'ECO8'})
        retry = data['retryProbe']
        self.assertEqual(retry['build'],'kv260-retry')
        self.assertEqual({s['requirement'] for s in data['scope'] if s['build']==retry['build']},
                         {'need/retry','nand/N30'})
        sync=data['syncProbe']
        self.assertEqual(sync['design_state'],'failed')
        self.assertEqual(sync['n30_failures'],192)
        self.assertEqual({s['requirement'] for s in data['scope'] if s['build']==sync['build']},
                         {'need/retry','nand/N30'})
        self.assertEqual(data['upperOverlay']['predecessor'],data['earlierUppers'][0]['revision'])
        self.assertEqual([u['revision'] for u in data['earlierUppers'][-2:]],['ECO11','ECO10'])
        adapters={a['build']:a for a in data['adapterStreams']}
        adapter=adapters['eco11-adapter-syncadapter']
        self.assertEqual(adapter['member'],'adapter_local/ucie_adapter_wrap_ECO11.gds.gz')
        self.assertNotEqual(adapter['sha256'],data['upperOverlay']['sha256'])
        self.assertEqual(adapter['router_drc'],0)
        self.assertGreater(adapter['wire_markers'],0)
        self.assertEqual(adapter['violations'],adapter['geometry_markers']+adapter['latchup'])
        self.assertFalse(adapter['in_base_die'] or adapter['signoff'])
        self.assertEqual({r['corner'] for r in data['adapterExtraction'] if r['build']=='eco11-adapter-syncadapter'},
                         {'SS','FF'})
        tap=next(t for t in data['adapterTaps'] if t['build']=='eco12-adapter-tap')
        self.assertEqual(tap['baseline'],adapter['build'])
        revised=adapters[tap['build']]
        self.assertEqual(revised['latchup'],0)
        self.assertGreater(revised['geometry_markers'],0)
        self.assertFalse(revised['in_base_die'] or revised['signoff'])
        self.assertEqual(revised['violations'],sum(r['markers'] for r in data['adapterRules'] if r['build']==tap['build']))
        evidence=json.loads((portal.ROOT/'wiki/evidence/eco11/simulations.json').read_text())['runs']
        self.assertEqual({r['attempt']:(r['passed'],r['failed']) for r in data['eco11Regressions']},
                         {'eco11-'+key:(item['passed'],len(item['failed'])) for key,item in evidence.items()})
        self.assertEqual({(r['attempt'],r['test']) for r in data['eco11Failures']},
                         {('eco11-'+key,test) for key,item in evidence.items() for test in item['failed']})
        pages = portal.outputs(self.db)
        wiki=pages[portal.ROOT/'wiki/V10.md']
        self.assertIn('[KV-016](evidence/eco10/kv260.json) | kv260-retry | pass |',wiki)
        self.assertIn('[KV-017](evidence/eco11/kv260.json) | kv260-sync | failed |',wiki)
        self.assertIn('[KV-018](evidence/eco12/kv260.json) | kv260-host | pass |',wiki)
        self.assertIn('[KV-019](evidence/eco13/kv260.json) | kv260-sense |',wiki)
        self.assertIn('#archive/gds-eco11-assembly',wiki)
        self.assertIn('#archive/gds-eco11-adapter',wiki)
        self.assertIn('#archive/gds-eco12-assembly',wiki)
        self.assertIn('#archive/gds-eco12-adapter',wiki)
        self.assertIn('#archive/gds-eco12-adapter-hold',wiki)
        self.assertIn('evidence/eco15/movement.json',wiki)
        self.assertIn('Retired and replaced',wiki)
        self.assertIn('[ECO12-full audit](VersionAudit.md)',wiki)
        self.assertIn(f"covers {len(runs)} P&R attempts across {len({r['version'] for r in runs})} RTL versions",wiki)

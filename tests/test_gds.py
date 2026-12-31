"""Cross-check physical, functional and archive boundaries against the 31 December run."""
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.context import collect
from tools.engineering import archive

ROOT=Path(__file__).resolve().parents[1]


class StreamTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql,*args):
        return self.db.execute(sql,args).fetchall()

    def test_scope_and_verdict(self):
        self.assertEqual(self.rows('SELECT kind,count(*),sum(faults) FROM eng_gds_status GROUP BY kind ORDER BY kind'),
                         [('existing DEF',12,0),('new route',92,0)])
        self.assertEqual(self.rows("""SELECT count(DISTINCT gds_sha256),sum(router_drc),sum(markers>0),
              sum(signoff='not assessed'),sum(matched_labels=pins) FROM eng_gds_status"""),[(104,0,104,104,104)])
        self.assertEqual(self.rows("SELECT top,count(*) FROM eng_gds_status WHERE timing='met' GROUP BY top ORDER BY top"),
                         [('hbf_rd_plane',8),('ucie_adapter_lsm',8),('ucie_adapter_rx',3)])
        self.assertEqual(self.rows('SELECT count(*) FROM eng_gds_corner'),[(208,)])
        self.assertEqual(self.rows('SELECT count(DISTINCT requirement) FROM eng_gds_trace'),[(27,)])
        self.assertEqual(self.rows('SELECT standard_cells FROM ppa_package_totals'),[(1485861708,)])
        self.assertEqual(self.rows('PRAGMA foreign_key_check'),[])

    def test_target_is_separate_from_sweep(self):
        self.assertEqual(self.rows("""SELECT period_ps,timing,replay,seeds,max_electrical,worst_setup_ps FROM eng_gds_status
                          WHERE build='gds-reset'"""),[(900,'open','pass',512,13,-206.361)])
        self.assertEqual(self.rows("""SELECT period_ps,setup_ps,electrical FROM eng_gds_sweep
            WHERE build='gds-reset' AND corner='SS' ORDER BY period_ps"""),[(900,-206.361,13),(1150,43.639,13)])
        self.assertEqual(self.rows("""SELECT build,replay FROM eng_gds_status WHERE replay!='not run' AND build NOT IN (SELECT build FROM eng_p0) ORDER BY build"""),
                         [('gds-bank-guard-p2via','pass'),('gds-direct-guard-p2via','pass'),
                          ('gds-probe','fail'),('gds-probe-eco','fail'),('gds-read','pass'),('gds-reset','pass'),
                          ('gds-reset-eco','pass'),('gds-reset-guard-p2via','pass'),
                          ('gds-rx128-guard-p2via','pass'),('gds-rx64-guard-p2via','pass')])

    def test_matched_routes(self):
        self.assertEqual(self.rows('SELECT count(*) FROM eng_gds_delta'),[(27,)])
        self.assertEqual(self.rows("""SELECT before_wires,after_wires,before_electrical,after_electrical,
                         before_hold_ps,after_hold_ps,after_setup_ps FROM eng_gds_delta
                         WHERE build='gds-rx-139-guard-p2via'"""),[(2108,118,8,0,-12.004,-4.03,-667.652)])
        self.assertEqual(self.rows("""SELECT count(*),sum(markers>0) FROM eng_gds_status
                         WHERE timing='met' AND wire_markers=0"""),[(3,3)])
        self.assertEqual(self.rows("""SELECT period_ps,min(setup_ps) FROM eng_gds_sweep
                         WHERE build='gds-reset-guard-p2via' GROUP BY period_ps ORDER BY period_ps"""),
                         [(900,-172.827),(1150,77.173)])

    def test_separate_partial_hierarchy(self):
        self.assertEqual(self.rows("SELECT status,channels,hierarchy_cells FROM eng_die"),
                         [('partial hierarchy',16,604)])
        self.assertEqual(self.rows("""SELECT replaced,count(*),sum(placements) FROM eng_die_macro
                         GROUP BY replaced ORDER BY replaced"""),[(0,1,64),(1,4,160)])
        for cell,replaced,delta in self.rows("SELECT cell,replaced,xor_dbu2 FROM eng_die_macro"):
            changed={int(k) for k,v in json.loads(delta).items() if v}
            self.assertEqual(changed,{40,45,50} if cell=='hbf_ecc_dec' else set())
            self.assertEqual(replaced,int(not changed))

    def test_corner_qualification(self):
        self.assertEqual(self.rows('SELECT * FROM eng_corner_conditions ORDER BY corner'),
                         [('FF',5,2,'mixed PVT'),('SS',5,1,'uniform headers')])
        self.assertEqual(self.rows("""SELECT nominal_v,nominal_c FROM eng_liberty
                                WHERE corner='FF' AND path LIKE '%SIMPLE%'"""),[(0.7,25.0)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_gds_status WHERE ff_library='mixed PVT'"),
                         [(0,)])
        self.assertEqual(self.rows('SELECT count(*) FROM eng_retime'), [(92,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_history h JOIN eng_gds_status s USING(build)
                               WHERE h.layout_cells=s.non_fill_tap AND h.worst_setup_ps=s.worst_setup_ps
                               AND h.worst_hold_ps=s.worst_hold_ps"""), [(104,)])
        self.assertEqual(self.rows('SELECT count(*) FROM eng_latest_corner WHERE first_hold_ps>=0 AND hold_ps<0'), [(5,)])
        self.assertEqual(self.rows("""SELECT nominal_v,nominal_c,count(*) FROM eng_aligned_liberty
                                GROUP BY nominal_v,nominal_c ORDER BY nominal_v"""), [(0.63,100,5),(0.77,0,5)])
        self.assertEqual(self.rows("""SELECT first_hold_ps,hold_ps FROM eng_latest_corner
                              WHERE build='gds-rx-139-guard-p2via' AND corner='FF'"""), [(0.416,-4.03)])

    def test_rtl_candidate_evidence(self):
        self.assertEqual(self.rows("""SELECT count(*),sum(check_status='Not tested'),sum(check_status='XSim failed')
                                FROM eng_candidate_delta"""), [(49,2,1)])
        self.assertEqual(self.rows("""SELECT replay,rtl_check FROM eng_gds_status WHERE build='gds-bank-guard-p2via'"""),
                         [('pass','XSim failed')])
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT version) FROM rtl_build
                           WHERE build IN ('kv260-direct','gds-direct-guard-p2via')"""), [(2,1)])
        self.assertEqual(self.rows("""SELECT a.build,a.outcome,a.restored,a.input_sha256=b.bitstream_sha256
                       FROM eng_attempt a JOIN fpga_run b ON b.id='K26-DIRECT' WHERE a.id='KV-004'"""),
                         [('kv260-direct','pass','k26-starter-kits.bit.bin operating',1)])
        self.assertEqual(self.rows("""SELECT build,cycles,replay,old_setup_ps,worst_setup_ps,worst_hold_ps,max_electrical
                                 FROM eng_candidate_delta WHERE build LIKE 'gds-rx%-guard-p2via' ORDER BY build"""),
                         [('gds-rx128-guard-p2via',32768,'pass',-667.652,-177.742,1.289,8),
                          ('gds-rx64-guard-p2via',32768,'pass',-667.652,-227.858,-2.058,0)])
        rx=collect(self.db,'UCIE-HDR',True)['requirements'][0]
        self.assertEqual(len(rx['gds_candidates']),34)
        self.assertEqual({r['library'] for r in rx['gds_sensitivity']},{'aligned','historical mixed FF'})
        self.assertEqual(self.rows('SELECT count(*) FROM eng_gds_sweep'), [(652,)])

    def test_eco7_directory_scope(self):
        self.assertEqual(self.rows("""SELECT count(*),sum(replay='pass'),sum(timing='met'),
          sum(board_job IS NOT NULL),sum(max_electrical=0) FROM eng_p0 WHERE campaign='ECO7'"""),
          [(6,6,0,4,4)])
        self.assertEqual(self.rows("""SELECT build,first_screen_ps FROM eng_p0 WHERE campaign='ECO7'
          AND first_screen_ps IS NOT NULL ORDER BY build"""),
          [('gds-capq-base',2500),('gds-slice0-fit',3000),('gds-sliceq-base',2250)])
        self.assertEqual(self.rows("""SELECT a.id,p.worst_setup_ps,p.worst_hold_ps,p.wire_markers
          FROM eng_p0 p JOIN eng_attempt a ON p.board_job=a.id JOIN rtl_build b ON a.build=b.build
          WHERE p.campaign='ECO7' AND a.outcome='pass'
          AND (SELECT count(*) FROM rtl_file h JOIN rtl_file f USING(path,sha256)
               WHERE h.version=p.version AND f.version=b.version)=5 ORDER BY a.id"""),
          [('KV-010',-371.031,11.303,866),('KV-011',-768.904,0.086,1076),
           ('KV-012',-369.16,4.063,310),('KV-013',-706.464,9.666,112)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_gds_sweep WHERE archive='gds-eco7-sta'"""),[(132,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_candidate_delta d JOIN eng_p0 p USING(build)
          WHERE p.campaign='ECO7' AND p.recipe<>'base'"""),[(0,)])

    def test_eco5_physical_and_board_scope(self):
        self.assertEqual(self.rows("""SELECT count(*),sum(replay='pass'),count(DISTINCT board_job),
            sum(board_job IS NOT NULL),count(DISTINCT version),sum(signoff='not assessed')
            FROM eng_p0 WHERE campaign='ECO5'"""),[(26,20,3,16,6,26)])
        self.assertEqual(self.rows("""SELECT board_job,count(*),sum(cycles=170769)
            FROM eng_p0 WHERE campaign='ECO5' AND board_job IS NOT NULL GROUP BY board_job ORDER BY board_job"""),
            [('KV-007',2,1),('KV-008',2,1),('KV-009',12,0)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_gds_sweep WHERE archive='gds-eco5-sta'"""),[(260,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_p0 WHERE campaign='ECO5'
            AND top='ucie_adapter_rx' AND board_job='KV-009' AND build LIKE 'gds-evtbnd-%'"""), [(12,)])

    def test_rx_event_margin_and_readback(self):
        self.assertEqual(self.rows("""SELECT build,worst_setup_ps,worst_hold_ps,cycles,router_drc,max_electrical
                FROM eng_p0 WHERE campaign='ECO5' AND timing='met' ORDER BY build"""),
                [('gds-evtbnd-bank',8.3,7.568,32768,0,0),('gds-evtbnd-bank4',2.841,7.351,32768,0,0),
                 ('gds-evtbnd-row',9.031,6.405,32768,0,0)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_p0 WHERE campaign='ECO5' AND timing='met'
                AND markers>0 AND signoff='not assessed' AND replay='pass'"""),[(3,)])

    def test_channel_layout_is_partial(self):
        self.assertEqual(self.rows("""SELECT channels,std_per_channel,physical_pin_count,planned_pin_count,
            signal_ports,rails,signal_nets,drawn,undrawn,planned_endpoint,routed,signoff FROM eng_channel_layout"""),
            [(16,27377,25462,19879,9418,1152,54008,13113,40895,11234,0,0)])
        self.assertEqual(self.rows("""SELECT count(*),sum(aligned),sum(overflow>0) FROM eng_channel_grt"""),[(13,10,13)])
        rows=collect(self.db,'hbf_base_die_ch',True)['requirements']
        self.assertEqual(len(rows),12)
        self.assertTrue({'NAND-BW-03','need/channels','need/rate'} <= {r['id'] for r in rows})
        self.assertEqual({r['id'] for r in rows},
            {r['id'] for r in collect(self.db,'gds-eco5-channel',True)['requirements']})
        self.assertTrue(all(r['channel_layout']['routed']==0 and len(r['channel_grt'])==13 for r in rows))

    def test_parent_integration_is_partial_and_clock_units_are_bound(self):
        self.assertEqual(self.rows("""SELECT channels,directory_positions,directory_pins,directory_stripes,
               drawn,undrawn,routed_endpoints,placed_endpoints,ram_abstracts,unresolved,routed,signoff
               FROM eng_integration WHERE revision='ECO7'"""),
                         [(16,64,396,64,13113,40895,9812,3301,29,0,0,0)])
        self.assertEqual(self.rows("""SELECT block,layout_stage,std_cells,signal_pins,overflow,router_drc,
                    wire_markers,setup_ps,hold_ps,ss_mw,ff_mw FROM eng_parent_status ORDER BY block"""),
            [('hbf_dat','cts',116196,4421,1711707,None,None,-3335.216,-995.118,None,None),
             ('hbf_rd_core','cts',64303,6827,600129,None,None,-62986.062,-932.038,None,None),
             ('ucie_adapter_wrap','routed',72694,8631,0,0,15033,-1408.284,-176.861,74.7,89.0)])
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT sdc),count(power_mw)
                          FROM eng_parent_corner"""),[(6,6,2)])
        self.assertEqual(self.rows("""SELECT trial,overflow FROM eng_parent_trial
            WHERE trial LIKE 'Read core%' ORDER BY trial"""),
            [('Read core before iterations',2323103),('Read core with diamond placement',714379)])
        hits=collect(self.db,'gds-eco7-assembly',True)['requirements']
        self.assertEqual(len(hits),12)
        self.assertTrue(all(r['integration'][0]['routed']==0 and len(r['parent_stages'])==3
                            and len(r['parent_timing'])==6 for r in hits))
        key=hits[0]['integration'][0]['sha256']
        self.assertEqual({r['id'] for r in hits},{r['id'] for r in collect(self.db,key,False)['requirements']})

    def test_pin_changes_preserve_all_existing_physical_pairs(self):
        self.assertEqual(self.rows("""SELECT variant,moved,drawn,added,retired,undrawn,
            drawn-planned_endpoint, gds_sha256 IS NOT NULL FROM eng_channel_pin_eco ORDER BY moved"""),
            [('control',0,5980,0,0,48028,1879,1),('north',3968,9810,3830,0,44198,1879,0),
             ('facing',7383,13113,7133,0,40895,1879,1)])
        self.assertEqual(self.rows("""SELECT trial,overflow FROM eng_channel_grt
            WHERE trial IN ('control-1','north-1','facing-1','facing-6','wide-6') ORDER BY trial"""),
            [('control-1',600174),('facing-1',255297),('facing-6',98522),('north-1',255297),('wide-6',90400)])
        self.assertEqual(self.rows("""SELECT g.trial FROM eng_channel_grt g JOIN eng_channel_overflow l USING(trial)
            GROUP BY g.trial HAVING sum(l.overflow)<>g.overflow"""),[])
        self.assertEqual(self.rows("""SELECT COUNT(DISTINCT trial) FROM eng_channel_overflow"""),[(8,)])
        self.assertEqual(self.rows("""SELECT trial,round(io_ps,3),setup_from,setup_ps,hold_ps
            FROM eng_channel_ss ORDER BY trial"""),
            [('facing-6',3760.529,'cold',-4552.179,-1372.685),('wide-6',3620.822,'cold',-4552.463,-1660.703)])
        for term in ('gds-eco6-channel','facing-6','gds-eco6-route'):
            rows=collect(self.db,term,True)['requirements']
            self.assertEqual(len(rows),12)
            self.assertTrue(all(r['channel_layout']['drawn']==13113 and len(r['channel_pins'])==3 for r in rows))
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_channel_pin_eco p
            JOIN eng_member m ON m.archive=p.gds_archive AND m.path=p.gds_member
            WHERE p.gds_sha256=m.sha256"""),[(2,)])

    def test_channel_endpoint_classes(self):
        self.assertEqual(self.rows("""SELECT first_pin,second_pin,net_count FROM eng_channel_contacts
            ORDER BY first_pin,second_pin"""),[('layout','layout',1879),('layout','plan',6308),
            ('plan','plan',948),('plan','port',3978)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_channel_iteration i
            JOIN eng_channel_grt g USING(trial) WHERE g.iterations IN (10,20) AND i.started>=g.iterations
            AND i.ndr_changes>=0"""),[(2,)])

    def test_stopped_routing_is_separate_from_completed_guides(self):
        self.assertEqual(self.rows("SELECT trial,started,ndr_changes FROM eng_channel_iteration ORDER BY trial"),
                         [('facing-10',10,7),('wide-20',55,16)])
        self.assertEqual(self.rows("SELECT trial,started,batches FROM eng_channel_stop"),[('facing-20',88,5)])
        self.assertEqual(self.rows("SELECT trial FROM eng_channel_stop JOIN eng_channel_grt USING(trial)"),[])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_channel_grt"),[(13,)])

    def test_rx_probe_rejects_false_passes(self):
        from tools.engineering.runner import compare
        raw=(ROOT/'runs/2026-12-31-evtbnd/fpga/board.log').read_bytes()
        self.assertTrue(compare(raw,True,'kv260-evtbnd'))
        for marker in (b'RESTORED',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED',b'detected=8',b'word=c040',b'word=8040'):
            self.assertIn(marker,raw)
            with self.subTest(marker=marker),self.assertRaises(ValueError):
                compare(raw.replace(marker,b'bad',1),True,'kv260-evtbnd')

    def test_p0_replay_and_power(self):
        self.assertEqual(self.rows("""SELECT count(*),sum(replay='pass'),sum(timing='met'),sum(board_job IS NOT NULL),
                           sum(first_screen_ps IS NOT NULL),count(DISTINCT gds_sha256) FROM eng_p0 WHERE campaign='P0'"""),
                         [(20,9,0,2,5,20)])
        self.assertEqual(self.rows("""SELECT board_job,cycles,worst_setup_ps,worst_hold_ps FROM eng_p0
                               WHERE campaign='P0' AND board_job IS NOT NULL ORDER BY board_job"""),
                         [('KV-005',169677,-253.845,-3.016),('KV-006',170769,-409.993,-0.148)])
        self.assertEqual(self.rows("""SELECT build,first_screen_ps,worst_setup_ps,worst_hold_ps FROM eng_p0
                 WHERE campaign='P0' AND top='ucie_adapter_rx' AND max_electrical=0 AND worst_hold_ps>=0
                 ORDER BY worst_setup_ps DESC LIMIT 1"""), [('gds-rx512-port',1150,-113.343,4.765)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_p0_power WHERE total_mw>0"),[(104,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_p0 WHERE build IN
                  (SELECT build FROM eng_gds_delta) AND mode='physical'"""), [(6,)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_gds_sweep WHERE archive='gds-p0-sta'"),[(200,)])
        from tools.engineering import runner
        raw=(ROOT/'engineering/records/jobs/KV-006/run.log').read_bytes()
        with self.assertRaises(ValueError):
            runner.compare(raw,True,'kv260-tile')
        with self.assertRaises(ValueError):
            runner.compare(raw.replace(b'170769',b'169677'),True,'kv260-tileq')
        self.assertTrue(runner.compare(raw,True,'kv260-tileq'))

    def test_reopened_assembly_and_memory_boundary(self):
        self.assertEqual(self.rows("""SELECT channels,hierarchy_cells,channel_placements,pin_chain,
                         ram_abstracts,unresolved FROM eng_die_assembly"""),[(16,1162,288,128,21,0)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_die_ram"),[(21,)])
        self.assertEqual(self.rows("SELECT placements,signals,pins_on_metal,errors FROM eng_die_component WHERE cell='hbf_ecc_dec'"),
                         [(64,1111,1111,0)])
        digest=self.rows('SELECT sha256 FROM eng_die_assembly')[0][0]
        for name in ('need/ecc',digest,'SS-ECC'):
            result=next(x for x in collect(self.db,name,True)['requirements'] if x['id']=='need/ecc')
            self.assertEqual(result['die_assembly']['sha256'],digest)
            self.assertEqual(len(result['die_assembly']['memory']),21)
            self.assertIn('channel signal routing',result['die_assembly']['missing'])

    def test_grid_evidence_and_activity(self):
        self.assertEqual(self.rows("""SELECT activity,seeds,warning,count(*) FROM eng_grid
                         GROUP BY activity,seeds,warning ORDER BY seeds"""),
                         [('vectorless',0,'STA-2402',6),('VCD',8,None,8)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_grid_history"), [(26,)])
        self.assertEqual(self.rows("""SELECT rail_v,total_mw FROM eng_grid
                         WHERE build='gds-direct-guard-p2via' ORDER BY corner"""),[(0.77,14.697195),(0.63,8.9308796)])
        self.assertEqual(self.rows("""SELECT annotated,unannotated,total_mw,vdd_drop_mv,vss_drop_mv
                         FROM eng_grid WHERE build='gds-reset-guard-p2via' AND corner='SS'"""),
                         [(104945,2,8.9877611,0.75,0.801)])
        r=next(x for x in collect(self.db,'gds-grid-reset-guard-p2via',True)['requirements']
               if x['id']=='need/retry')
        self.assertEqual({x['corner'] for x in r['grid'] if x['build']=='gds-reset-guard-p2via'},{'SS','FF'})
        self.assertIn('gds-reset-guard-p2via',{x['build'] for x in r['gds_changes']})

    def test_reset_candidate_on_board(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT version) FROM rtl_build
                          WHERE build IN ('kv260-reset','gds-reset','gds-reset-eco','gds-reset-guard-p2via')"""),
                         [(4,1)])
        self.assertEqual(self.rows("""SELECT a.build,a.outcome,a.restored,a.input_sha256=b.bitstream_sha256
                       FROM eng_attempt a JOIN fpga_run b ON b.id='K26-RESET' WHERE a.id='KV-003'"""),
                         [('kv260-reset','pass','k26-starter-kits.bit.bin operating',1)])
        self.assertEqual(self.rows("SELECT count(DISTINCT proof_sha256) FROM eng_attempt WHERE id IN ('KV-002','KV-003')"),
                         [(1,)])

    def test_context_reverse_lookup(self):
        h=self.rows("SELECT gds_sha256 FROM eng_gds_status WHERE build='gds-reset'")[0][0]
        for name in ['gds-reset',h,'need/retry']:
            results=collect(self.db,name,True)['requirements']
            r=next(x for x in results if x['id']=='need/retry')
            m=next(x for x in r['gds'] if x['build']=='gds-reset')
            self.assertEqual(m['gds_sha256'],h)
            self.assertEqual(m['member'],'layout/probe.gds')
            self.assertTrue(any(x['period_ps']==1150 for x in r['gds_sensitivity']))
        rx=collect(self.db,'UCIE-HDR')['requirements'][0]
        self.assertEqual({x['top'] for x in rx['gds']},{'ucie_adapter_rx'})

    def test_composite_object_rechecks_generation_and_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            data=base/'top.gds'
            data.write_bytes(b'archive test')
            obj=archive.pack({'layout/top.gds':data},base,'sample')
            saved=base/Path(obj['key']).name
            info=json.dumps(dict(size=saved.stat().st_size,generation='42',component_count=4))
            def fake(*args):
                if args[0]=='objects':return info
                self.assertEqual(args[:2],('cp','gs://example-private/'+obj['key']+'#42'))
                shutil.copyfile(saved,args[-1])
            with patch.object(archive,'gcs',side_effect=fake):
                rec=archive.receipt('gs://example-private',saved,obj)
                self.assertEqual(rec['verification'],'generation download and SHA-256')
            with patch.object(archive,'gcs',return_value=json.dumps(dict(size=obj['bytes'],generation='42'))):
                with self.assertRaisesRegex(ValueError,'verification failed'):
                    archive.receipt('gs://example-private',saved,obj)
            def corrupt(*args):
                if args[0]=='objects':return info
                Path(args[-1]).write_bytes(bytes(obj['bytes']))
            with patch.object(archive,'gcs',side_effect=corrupt):
                with self.assertRaisesRegex(ValueError,'digest mismatch'):
                    archive.receipt('gs://example-private',saved,obj)

"""Check physical quantities independently of relationship multiplicity and acceptance."""
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3
import unittest

from tools.context import collect
from tools.physical import model, portal

ROOT = Path(__file__).resolve().parents[1]


class Physical(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        with closing(sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)) as src:
            src.backup(self.db)
        self.db.execute('PRAGMA foreign_keys=ON')

    def rows(self, sql):
        return self.db.execute(sql).fetchall()

    def test_counts_and_exclusions(self):
        model.check(self.db)
        self.assertEqual(self.rows('SELECT die,types,leaf_macros,missing_areas FROM ppa_die_totals ORDER BY 1'),
                         [('base',18,2496,0),('compute',27,85006,1)])
        self.assertEqual(self.rows('SELECT count(*),count(DISTINCT block),sum(package_cells) FROM ppa_inventory'),
                         [(45,44,2*686868742+4*28031056)])
        self.assertEqual(self.rows('SELECT count(*) FROM ppa_unplaced'),[(9,)])
        self.assertEqual(self.rows("SELECT catalog_cells,cells,hard_children,leaf_macros FROM ppa_block_status WHERE block='npu_strip'"),
                         [(None,0,15,0)])
        self.assertEqual(self.rows("SELECT id FROM ppa_gap_estimate WHERE scenario_cells IS NOT NULL ORDER BY id"),
                         [('dma',),('mcu',)])
        self.db.execute("UPDATE ppa_gap SET logic_mm2=1 WHERE id='dma'")
        self.assertEqual(self.rows("SELECT standard_cells FROM ppa_package_totals"),[(1485861708,)])

    def test_guard_against_count_corruption(self):
        self.db.execute("UPDATE ppa_placement SET copies=copies+1 WHERE block='pe_row_fp4'")
        with self.assertRaisesRegex(ValueError,'Nested block'):
            model.check(self.db)
        self.db.rollback()
        self.db.execute("UPDATE ppa_stage SET cells=1 WHERE block='hbf_rd_dir' AND phase IN "
                        "(SELECT size_phase FROM ppa_block WHERE block='hbf_rd_dir')")
        with self.assertRaisesRegex(ValueError,'Block count mismatch'):
            model.check(self.db)

    def test_coverage(self):
        self.assertEqual(self.rows("SELECT count(*) FROM ppa_mapping_coverage WHERE linked_ips=0"),[(21,)])
        self.assertEqual(self.rows("SELECT parent FROM ppa_parent_context WHERE block='pe_row_fp4' AND requirement='npu/R1'"),[('pe_group_fp4',)])
        self.assertEqual(self.rows("SELECT count(*) FROM ppa_stage"),[(260,)])
        self.assertEqual(self.rows("SELECT freshness,count(*) FROM ppa_block_status GROUP BY 1 ORDER BY 1"),
                         [('Changed',10),('Matched',39),('Unknown',4)])
        self.assertEqual(self.rows("SELECT count(*) FROM ppa_plan"),self.rows("SELECT count(*) FROM ma_allocation"))
        self.assertEqual(self.rows("SELECT count(DISTINCT id) FROM ppa_trace"),[(160,)])
        self.assertEqual(self.rows("SELECT id,delta_instances,delta_um2 FROM ppa_change_delta ORDER BY id"),
                         [('F-01',None,None),('P-01',65,7)])
        self.assertEqual(self.rows("SELECT count(*) FROM ppa_change_trace WHERE id='P-01' AND relation='regression'"),[(4,)])
        self.assertEqual(self.rows("SELECT * FROM pragma_foreign_key_check"),[])
        self.db.executescript((ROOT/'db/physical_queries.sql').read_text())

    def test_retrieval_and_dashboard(self):
        self.assertEqual(len(collect(self.db,'PPA')['physical_inventory']['blocks']),45)
        self.assertEqual(len(collect(self.db,'PPA-base')['physical_inventory']['blocks']),18)
        self.assertTrue(collect(self.db,'pe_row_fp4')['physical_inventory']['phases'])
        self.assertTrue(collect(self.db,'need/ecc')['requirements'][0]['ppa'])
        self.assertTrue(collect(self.db,'sys/S31')['requirements'][0]['ppa_gap_candidates'])
        html=(ROOT/'physical.html').read_text()
        self.assertNotRegex(html,r'[가-힣]')
        data=json.loads(html.split('id="physical-data">')[1].split('</script>')[0])
        self.assertEqual(data,portal.payload(self.db))
        for f in (ROOT/'wiki/physical').glob('*.md'):
            for url in re.findall(r'\]\(([^)]+)\)',f.read_text()):
                if not url.startswith('https://'):
                    self.assertTrue((f.parent/url.split('#')[0]).is_file(),url)

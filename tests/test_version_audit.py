import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest

from tools.engineering import version_audit as audit


class CheckoutEvidence(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((audit.ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)
        self.snapshot=json.loads((audit.ROOT/'wiki/evidence/eco12/extended.json').read_bytes())

    def test_extended_matches_database(self):
        self.assertEqual(len(self.snapshot['files']),43)
        rows = list(self.db.execute("""SELECT label,matched,changed,unobserved,external
                FROM eng_parent_checkout_summary WHERE capture='ECO12-full'"""))
        versions = audit.compare(self.db,self.snapshot)
        self.assertEqual(set(versions),{r[0] for r in rows})
        for label,m,c,u,e in rows:
            record=versions[label]
            self.assertEqual((record['matched'],len(record['different']),
                              len(record['missing']),len(record['external'])),(m,c,u,e))
        self.assertEqual([(k,r['matched'],len(r['different'])) for k,r in versions.items()
                          if k in ['eco11-drain','eco12-directory-host','eco8-data','eco8-read','eco7-adapter']],
                         [('eco11-drain',17,0),('eco12-directory-host',3,2),('eco7-adapter',6,0),
                          ('eco8-data',16,1),('eco8-read',7,0)])
        self.assertEqual(versions['eco8-data']['different'][0]['path'],'rtl/hbf/hbf_wr_pln.sv')

    def test_uncommitted_change_and_missing_file_are_distinct(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            subprocess.run(['git','init','-q',str(root)],check=True)
            subprocess.run(['git','-C',str(root),'-c','user.name=Test','-c','user.email=test@example.invalid',
                            'commit','--allow-empty','--no-gpg-sign','-qm','test'],check=True)
            source=root/'rtl/hbf/hbf_wr_pln.sv'
            source.parent.mkdir(parents=True)
            source.write_text('// modified in worktree')
            current=audit.capture(self.db,root)
            item=audit.compare(self.db,current)['eco8-data']
            self.assertEqual((len(item['different']),len(item['missing'])),(1,16))
            self.assertEqual(item['different'][0]['path'],'rtl/hbf/hbf_wr_pln.sv')
            # A path outside rtl must never be included in the manifest.
            (source.parent/'hbf_rd_dir.sv').symlink_to(root/'unrelated')
            with self.assertRaisesRegex(ValueError,'outside'):
                audit.capture(self.db,root)

"""Offline regression tests for cross-repository publication and version history."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import sync81 as sync
from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]


class LedgerTests(unittest.TestCase):
    def test_materialized_sql_and_dashboard(self):
        saved = json.loads((ROOT/"sync/state.json").read_text())
        with closing(sqlite3.connect((ROOT/"db/soc.sqlite").as_uri()+"?mode=ro",uri=True)) as db:
            self.assertEqual(db.execute("select count(*) from sync_requirement").fetchone()[0],len(saved["items"]))
            self.assertEqual(db.execute("select count(*) from sync_difference").fetchone()[0],len(saved["mismatches"]))
            self.assertEqual(db.execute("select count(*) from sync_pending").fetchone()[0],
                             sum(bool(x["pending"]) for x in saved["items"].values()))
            x=collect(db,"sys/S31")
            self.assertEqual({r["repo"] for r in x["versions"]},{"knowledge","design"})
            self.assertIn("SS-FAULT",{r["target"] for r in x["mappings"]})
        for page in ("index.html","sdd.html"):
            html=(ROOT/page).read_text()
            self.assertEqual(json.loads(html.split('id="sync-data">')[1].split('</script>')[0]),saved)
            self.assertIn('Sync Status',html)

    def test_mapping_does_not_guess(self):
        ids={"a","b"}
        paths={"one":{"a"},"shared":ids}
        self.assertEqual(sync.match("a",{"target":"shared"},ids,paths),("exact ID",["a"]))
        self.assertEqual(sync.match("x",{"related":"a b"},ids,paths),("declared links",["a","b"]))
        self.assertEqual(sync.match("x",{"related":"missing a"},ids,paths),("review references",["a"]))
        self.assertEqual(sync.match("x",{"target":"one"},ids,paths),("unique source",["a"]))
        self.assertEqual(sync.match("x",{"target":"shared"},ids,paths),("ambiguous source",["a","b"]))
        self.assertEqual(sync.match("x",{"target":"absent"},ids,paths),("unmapped",[]))

    def test_mismatches_do_not_mutate_or_approve(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.deserialize((ROOT/"db/soc.sqlite").read_bytes())
            baseline=sync.projection(db,"knowledge")
            db.execute("update sdd_condition set result='pass' where id='sys/S31'")
            db.execute("delete from sdd_allocation where id='sys/S31'")
            db.execute("update requirement set implementation='absent' where id='sys/S31'")
            current=sync.projection(db,"knowledge")
            failures=sync.compare(current,baseline,["missing"])
            self.assertEqual({r[1] for r in failures},{"condition","allocation","implementation status","missing IP"})
            self.assertEqual(sync.compare(baseline,baseline,[]),[])
            self.assertFalse(db.execute("select 1 from sdd_work where approval is not null").fetchone())

    def test_real_commits_replay_edits_deletion_and_revert(self):
        with TemporaryDirectory() as folder:
            root=Path(folder)
            def git(*args):
                return subprocess.check_output(["git","-C",root,*args],text=True).strip()
            def commit():
                git("add",".")
                git("-c","user.name=Test","-c","user.email=test@example.invalid","commit","-qm","change")
                return git("rev-parse","HEAD")
            git("init","-q","-b","main")
            for path in sync.SOURCES["knowledge"]:
                f=root/path
                f.parent.mkdir(exist_ok=True)
                f.write_bytes((ROOT/path).read_bytes())
            base=commit()
            f=root/sync.INTAKE/"sample.json"
            f.parent.mkdir(parents=True)
            row=dict(id="test/NEW",domain="SYS",title="Completion",requirement="Only once",related="sys/S31")
            f.write_text(json.dumps(row))
            first=commit()
            f.write_text(json.dumps(dict(row,requirement="Exactly once")))
            commit()
            f.unlink()
            commit()
            f.write_text(json.dumps(row))
            last=commit()
            f.write_text("not committed")
            tree=sync.Tree(root,"knowledge",base,"HEAD")
            current,history,rev=tree.history()
            self.assertEqual(last,rev)
            versions=history["test/NEW"]
            self.assertEqual([v["change"] for v in versions],["added","changed","removed","restored"])
            self.assertEqual([v["version"] for v in versions],[1,2,3,4])
            self.assertEqual(versions[0]["hash"],versions[-1]["hash"])
            self.assertEqual(first,versions[0]["commit"])
            self.assertEqual(versions[1]["fields"],["requirement"])
            self.assertEqual(current["test/NEW"]["related"],"sys/S31")
            self.assertEqual(len(history["sys/S31"]),1)

    def test_source_identity_and_intake_validation(self):
        row=dict(id="test/NEW",domain="SYS",title="Acceptance",requirement="Only once")
        with patch.object(sync,"design_rows",return_value={}):
            with self.assertRaises(ValueError):
                sync.catalog("design",{sync.INTAKE+"a.json":json.dumps(dict(row,target="../bad"))})
            with self.assertRaises(ValueError):
                sync.catalog("design",{sync.INTAKE+name+".json":json.dumps(row) for name in ["a","b"]})

    def test_duplicate_event_is_a_noop_and_stale_check_fails(self):
        with TemporaryDirectory() as folder:
            target=Path(folder)/"state.json"
            first={"fingerprint":"a","version":"8.1"}
            sync.publish(first,target)
            saved=target.read_bytes()
            sync.publish(first,target)
            sync.publish(first,target,check=True)
            self.assertEqual(saved,target.read_bytes())
            with self.assertRaises(ValueError):
                sync.publish({"fingerprint":"b","version":"8.1"},target,check=True)
            self.assertEqual(saved,target.read_bytes())

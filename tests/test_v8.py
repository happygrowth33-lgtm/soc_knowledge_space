"""Run the real Git detector against small, isolated repositories. No vendor sources needed."""
import json
from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import v8

ROOT=Path(__file__).resolve().parents[1]
CHIP="rtl/hbf/hbf_cmd.sv"
REPORT="verification/sdd/ci.json"


def git(path,*args):
    return subprocess.check_output(["git","-C",path,*args],text=True).strip()


def put(repo,path,body):
    target=repo/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(body)


def commit(repo):
    git(repo,"add","-A")
    git(repo,"-c","user.name=V8 test","-c","user.email=test@example.invalid",
        "-c","commit.gpgsign=false","commit","--quiet","-m","fixture")
    return git(repo,"rev-parse","HEAD")


class Scanner(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ks=Path(tmp.name)/"knowledge"
        self.gds=Path(tmp.name)/"design"
        for path in (self.ks,self.gds):
            path.mkdir()
            git(path,"init","-q")
        (self.ks/"db").mkdir()
        shutil.copyfile(ROOT/"db/soc.sqlite",self.ks/"db/soc.sqlite")
        put(self.ks,"data/architecture.toml",'[SOC-03]\ntitle="A"\n')
        f=self.gds/v8.MAP/"trace.sqlite"
        f.parent.mkdir(parents=True)
        with closing(sqlite3.connect(f)) as db:
            db.executescript("""create table sdd_impact(ip_id,kind,reference);
              insert into sdd_impact values('nand/N07','test','test/tb/basic.py::traffic');
              create table hbf_test(requirement_id,clause_id,test_id,file,command);""")
        put(self.gds,CHIP,"version one")
        put(self.gds,"tb/basic.py","version one")
        self.knowledge=commit(self.ks)
        self.design=commit(self.gds)
        swapped=patch.dict(v8.BASE,{"knowledge":self.knowledge,"design":self.design})
        swapped.start()
        self.addCleanup(swapped.stop)

    def scan(self):
        return v8.scan(v8.Repo("knowledge",self.ks,"HEAD"),v8.Repo("design",self.gds,"HEAD"))

    def report(self,design,status="pass",runs=("cmd","cmd0","cmd8"),test="traffic"):
        put(self.gds,REPORT,json.dumps({"version":1,"design":design,"knowledge":self.knowledge,
            "run":runs[0],"cases":[{"id":"nand/N07","condition":"all.traffic","test":test,"outcome":status}]}))
        for run in runs[1:]:
            put(self.gds,REPORT.replace("ci.",run+"."),json.dumps({"version":1,"design":design,
                "knowledge":self.knowledge,"run":run,"cases":[{"id":"nand/N07",
                "condition":"all.traffic","test":test,"outcome":"pass"}]}))
        commit(self.gds)

    def test_change_coverage_second_edit_and_removal(self):
        put(self.gds,CHIP,"version two")
        d=commit(self.gds)
        baseline=self.scan()
        self.assertEqual(baseline["items"]["nand/N07"]["state"],"required")
        self.assertEqual(baseline["items"]["sys/S31"]["state"],"unchanged")
        self.report(d,runs=("cmd",))
        self.assertEqual(len(self.scan()["items"]["nand/N07"]["pending"]),2)
        self.report(d)
        fresh=self.scan()
        self.assertEqual(fresh["items"]["nand/N07"]["state"],"covered")
        put(self.gds,"README.md","non-design change")
        commit(self.gds)
        self.assertEqual(fresh,self.scan())
        put(self.gds,"tb/basic.py","new bench")
        commit(self.gds)
        stale=self.scan()["items"]["nand/N07"]
        self.assertEqual(stale["state"],"required")
        self.assertEqual({x[6] for x in stale["results"]},{"stale"})
        (self.gds/REPORT).unlink()
        commit(self.gds)
        self.assertIn("missing",{x[2] for x in self.scan()["items"]["nand/N07"]["changes"]})

    def test_failed_and_wrong_identity_cannot_clear(self):
        self.report(self.design,"fail")
        self.assertEqual(self.scan()["items"]["nand/N07"]["state"],"required")
        self.report(self.design,test="wrong-test")
        self.assertEqual(self.scan()["items"]["nand/N07"]["state"],"review")
        self.report("b"*40)
        data=self.scan()["items"]["nand/N07"]
        self.assertEqual(data["state"],"review")
        self.assertTrue(all(x[6]=="unversioned" for x in data["results"]))

    def test_parent_change_propagates_only_to_children(self):
        put(self.ks,"data/architecture.toml",'[SOC-03]\ntitle="B"\n')
        commit(self.ks)
        data=self.scan()["items"]
        with closing(sqlite3.connect(self.ks/"db/soc.sqlite")) as db:
            expected={row[0] for row in db.execute("select id from requirement where soc='SOC-03'")}
        self.assertEqual({k for k,item in data.items() if item["state"]!="unchanged"},expected)
        self.assertEqual(data["nand/N30"]["state"],"required")
        self.assertEqual(data["need/power_up"]["state"],"unchanged")

    def test_deleted_source_unknown_file_and_uncommitted(self):
        (self.gds/CHIP).rename(self.gds/"rtl/hbf/new_cmd.sv")
        self.assertTrue(all(v["state"]=="unchanged" for v in self.scan()["items"].values()))
        commit(self.gds)
        result=self.scan()
        self.assertEqual(result["changes"]["design"][CHIP],"D")
        self.assertEqual(result["items"]["nand/N07"]["state"],"required")
        self.assertEqual(result["unmapped"][0][1],"rtl/hbf/new_cmd.sv")

    def test_junit_failure_and_malformed(self):
        xml=f'''<testsuites><testsuite><properties><property name="design" value="{self.design}"/>
          <property name="knowledge" value="{self.knowledge}"/><property name="run" value="cmd"/>
          </properties><testcase name="traffic" id="nand/N07" condition="all.traffic">
          <failure message="counterexample"/></testcase></testsuite></testsuites>'''
        put(self.ks,"runs/ci/sdd-results.xml",xml)
        commit(self.ks)
        x=self.scan()["items"]["nand/N07"]
        self.assertEqual(x["results"][0][5:7],["fail","current"])
        self.assertEqual(x["state"],"required")
        put(self.ks,"runs/ci/sdd-results.xml","<testsuite/>")
        commit(self.ks)
        with self.assertRaisesRegex(ValueError,"Empty result"):
            self.scan()

    def test_native_regression_log(self):
        put(self.gds,"ontology/mapping/mapwork/ac/runs/storage.json",
            json.dumps({"runs":{"cmd":{"tests":{"traffic":"fail"}}}}))
        commit(self.gds)
        result=self.scan()["items"]["nand/N07"]
        self.assertEqual(result["state"],"required")
        self.assertTrue(any(x[5]=="fail" and x[6]=="unversioned" for x in result["results"]))

    def test_routed_variants_stay_separate(self):
        data=json.loads((ROOT/'data/v8.json').read_text())
        run='2026-12-31-direct'
        results=[(key,*r[4:7]) for key,item in data['items'].items()
                 for r in item['results'] if r[2]==run]
        hbf={'need/retry','need/read_status','nand/N29','NAND-BW-02'}
        rx={'UCIE-HDR','UCIE-CANCEL','UCIE-CRC','ucie/1014','ucie/999_2'}
        self.assertEqual({k for k,test,status,v in results if 'KV260' in test and status=='pass'},hbf)
        self.assertEqual({k for k,test,status,v in results if status=='fail'},hbf)
        self.assertEqual({k for k,test,status,v in results if test.startswith('RX64')},rx)
        self.assertTrue(all(v=='variant' for k,test,status,v in results))
        self.assertFalse(any(data['items'][k]['state']=='covered' for k in rx|hbf))
        kv009={(key,*r[4:7]) for key,item in data['items'].items()
               for r in item['results'] if r[2]=='2026-12-31-evtbnd'}
        self.assertEqual(kv009,{(key,'KV-009 · '+tool,'pass','variant')
                                for key in rx for tool in ('Verilator','XSim','KV260')})
        self.assertFalse(any(p.startswith('runs/2026-12-31-') for _,p,_ in data['unmapped']))

    def test_probe_and_patch_digest_mismatches_fail_closed(self):
        class Bundle:
            changes={v8.EXPERIMENTS:'M'}
            def read(self,path):
                raw=(ROOT/path).read_bytes()
                return raw+b'x' if path==self.bad else raw

        for name in ('fpga/board.log','rx64.patch','rx-measured.txt'):
            repo=Bundle()
            repo.bad='runs/2026-12-31-direct/'+name
            with self.subTest(file=name),self.assertRaises(ValueError):
                list(v8.candidate_files(repo))

        for name in ('build.tcl','probe.sv','test.sv','kv260_probe.v','test_probe.c'):
            repo=Bundle()
            repo.bad='runs/2026-12-31-evtbnd/fpga/'+name
            with self.subTest(file=name),self.assertRaisesRegex(ValueError,'RX diagnostic source mismatch'):
                list(v8.candidate_files(repo))

    def test_published_data_matches_all_destinations(self):
        src=json.loads((ROOT/"data/v8.json").read_text())
        with closing(sqlite3.connect(ROOT/"db/soc.sqlite")) as db:
            states=dict(db.execute("select id,state from v8_status"))
            self.assertEqual(states,{k:x["state"] for k,x in src["items"].items()})
            self.assertFalse(db.execute("select id from v8_status where scope='proposal' and state='covered'").fetchall())
        html=(ROOT/"sdd.html").read_text()
        _,items=json.loads(html.split('id="payload">',1)[1].split("</script>",1)[0])
        self.assertEqual(src["items"],{x["id"]:x["v8"] for x in items})

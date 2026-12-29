"""Verify trace coverage and that proposal checks never inherit baseline sign-off."""
from math import ceil
from pathlib import Path
import sqlite3
import unittest
from unittest.mock import patch

from tools import ucie, wiki

ROOT = Path(__file__).resolve().parents[1]


class RequirementsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri()+"?mode=ro",uri=True)
        cls.addClassCleanup(cls.db.close)

    def test_plan_rollups(self):
        self.assertEqual(self.db.execute("select * from proposal_status order by ard").fetchall(), [
            ("NAND","ARD-07","SOC-07",9,5,3,1), ("NAND","ARD-08","SOC-08",12,7,4,1),
            ("UCIe","ARD-09","SOC-09",22,14,5,3), ("UCIe","ARD-10","SOC-10",19,7,8,4)])
        self.assertEqual(self.db.execute("""
            select count(distinct id),count(baseline),count(distinct subsystem) from trace
            where scope='proposal'""").fetchone(), (62,0,13))
        self.assertFalse(self.db.execute("""select * from trace where scope='proposal' and
            (stage not in ('not_run','external','unallocated','not_applicable') or
            verification_status='pass' or test_plan is null)""").fetchall())
        self.assertEqual(self.db.execute("""select count(distinct parent) from edge
            where relation='refines'""").fetchone()[0],62)

    def test_profiles_and_units(self):
        db = self.db
        data = dict(db.execute("select id,read_us from nand_profile"))
        self.assertEqual(list(data.values()).count(None),2)
        self.assertEqual(data["NAND-REF-04"],3)
        self.assertEqual(data["NAND-REF-05"],2)
        self.assertEqual([ceil(192000*t/4096) for t in (2,3)], [94,141])
        self.assertLess(128*4096/3,192000)
        self.assertEqual(db.execute("""select page_bytes/64*8-spare_bytes from nand_profile
                         where id='NAND-REF-01'""").fetchone()[0],256)
        self.assertEqual(db.execute("select count(distinct requirement) from profile_link").fetchone()[0],21)
        self.assertEqual(db.execute("""select verification_status from fw_status
            where reg='RDCFG' and requirement='NAND-ECC-03'""").fetchone(),("blocked",))

    def test_sections_and_physical_boundaries(self):
        db = self.db
        self.assertEqual(db.execute("""select count(*),sum(hits),min(first_page),max(last_page)
                                      from ucie_section""").fetchone(), (508,2231,38,587))
        self.assertEqual(db.execute("select count(distinct requirement) from section_link").fetchone()[0],41)
        self.assertEqual(db.execute("select count(*) from ucie_trace where requirement is null").fetchone()[0],236)
        self.assertEqual(db.execute("select count(*) from ucie_trace where scope='대상' and requirement is null").fetchone()[0],0)
        self.assertEqual(db.execute("select count(*) from ucie_section where scope='대상'").fetchone()[0],163)
        row = db.execute("""select u.first_page,t.ard,t.soc,t.subsystem,t.ip,t.verification,t.stage,t.historical_stage
             from ucie_trace u join trace t on u.requirement=t.id
             where u.id='3.7' and u.requirement='UCIE-CRC'""").fetchone()
        self.assertEqual(row,(92,"ARD-09","SOC-09","SS-REPLAY","IP-UCIE-CRC","V-UCIE-CRC","not_run","clock tree"))
        self.assertEqual(db.execute("select scope from ucie_section where id='5.3.4'").fetchone(),("제외안",))
        self.assertEqual(db.execute("select scope from ucie_section where id='5.3.3'").fetchone(),("대상",))
        self.assertEqual(db.execute("select scope from ucie_section where id='5.10'").fetchone(),("대상",))

    def test_no_raw_in_public_locator_export(self):
        rows=wiki.records("ucie_sections.tsv","section")
        for sid,r in rows.items():
            self.assertRegex(sid,r"^(?:[AB]|\d+)(?:\.\d+)*$")
            self.assertEqual(r["chapter"],sid.split(".")[0])
            for name,val in r.items():
                if name != "chapter":
                    self.assertTrue(val.isdecimal())
            self.assertGreaterEqual(int(r["hits"]),max(int(r[x]) for x in ucie.TYPES))

    def test_bad_references_and_false_pass_are_rejected(self):
        real = wiki.read
        raw = real("extensions.tsv")
        for old,new in [("UCIE@3.7","UCIE@11.9"),("nand/N30","nand/NOPE"),("HBF@16","HBF@131"),
                        ("planned","pass"),("GEO_R1","BAD_REG")]:
            self.assertIn(old,raw)
            with patch.object(wiki,"read",side_effect=lambda p:raw.replace(old,new,1) if p=="extensions.tsv" else real(p)):
                with self.assertRaises(ValueError):
                    wiki.compile_space()

    def test_extractor_without_pdf(self):
        self.assertEqual(ucie.classify("The path MUST NOT repeat and may retry"),["obligation","permission"])
        self.assertEqual(ucie.classify("This method is strongly recommended."),["guidance"])
        self.assertEqual(ucie.classify("ordinary statement"),[])
        entry = "Contents\n  1.2.3    First line\n         second line .... 92\n"
        self.assertEqual(list(ucie.contents([entry],1,1,"Contents")),[("1.2.3","First line second line",92)])
        with self.assertRaises(ValueError):
            ucie.parse(["bad pdf"])

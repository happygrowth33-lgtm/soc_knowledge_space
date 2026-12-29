"""Cross-check the published artifacts, including an offline checkout without raw sources."""
from html.parser import HTMLParser
import json
from pathlib import Path
import sqlite3
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.jumps = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a":
            self.links.add(values["href"])
        if "data-mode" in values:
            self.jumps.add((values["data-mode"], values["data-id"]))


class PublishedDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        cls.addClassCleanup(cls.db.close)

    def test_sql_and_totals(self):
        db = self.db
        db.executescript((ROOT / "db/queries.sql").read_text(encoding="utf-8"))
        self.assertEqual(db.execute("PRAGMA integrity_check").fetchall(), [("ok",)])
        self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
        self.assertEqual(db.execute("""
            SELECT sum(total),sum(passed),sum(model_pass),sum(gap),sum(blocked),sum(deferred)
            FROM soc_status""").fetchone(), (200,49,1,135,8,7))
        self.assertEqual(db.execute("SELECT count(*) FROM pnr WHERE stage!='separate'").fetchone(), (53,))
        self.assertEqual(db.execute("SELECT count(*) FROM pnr_review").fetchone(), (7,))

    def test_firmware_to_changed_physical_block(self):
        row = self.db.execute("""
            SELECT DISTINCT f.reg,t.ard,t.soc,t.subsystem,t.ip,t.verification,f.baseline,t.stage
            FROM fw_status f JOIN trace t ON f.requirement=t.id
            WHERE f.offset_hex='0x330' AND f.requirement='nand/N30' AND t.block='hbf_rd_dir'
            AND t.impact IS NOT NULL AND f.observation IS NOT NULL""").fetchall()
        self.assertEqual(row, [("RDCFG","ARD-03","SOC-03","SS-ECC","IP-nand-N30",
                                "V-nand-N30","blocked","accepted")])

    def test_firmware_disambiguation(self):
        spaces = dict(self.db.execute("SELECT space,name FROM response WHERE code=4"))
        self.assertEqual(spaces, {"read":"ST_UECC","write":"C_LIMIT","sb":"SC_CA"})
        clear = set(self.db.execute("SELECT reg,name,access FROM field WHERE access IN ('W0C','W1C')"))
        self.assertEqual(clear, {("TMON","CES","W0C"), ("ISTAT","CAUSE","W1C")})

    def test_dashboard_all_destinations(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        data = json.loads(html.split('id="payload">', 1)[1].split("</script>", 1)[0])
        self.assertEqual({k: len(v) for k,v in data.items()}, {"ma":65, "fpga":262, "sdd":262, "arch":44, "retest":28, "req":200, "hbf":326, "draft":62, "spec":508, "fw":57, "fault":41, "pnr":53})
        links = Links()
        links.feed(html)
        destinations = set()
        for mode, entries in data.items():
            for item in entries:
                destinations.add((mode, item["id"]))
                links.feed(item["html"])
        links.close()
        self.assertEqual(len(destinations), sum(map(len, data.values())))
        self.assertFalse(links.jumps - destinations)
        self.assertGreater(len(links.links), 400)
        external = {r[0] for r in self.db.execute("select url from basis_link where url like 'https://%'")}
        external.update(r[0] for r in self.db.execute("select url from sdd_source"))
        for link in links.links - external:
            self.assertTrue((ROOT / link.split("#")[0]).is_file(), link)

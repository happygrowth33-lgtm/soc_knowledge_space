"""Publish the HBF review as a guide and three linked CSV files."""
from collections import Counter
import csv
import io
import json

RESULTS = {"pass":"Passed", "gap":"Needs evidence", "deferred":"Deferred", "blocked":"Blocked"}
STATES = {"tested":"Tested", "older":"Needs a rerun", "weak":"Limited evidence",
          "no test":"No test yet", "no result":"No result yet"}
CHAPTERS = {4:"Product and performance", 5:"UCIe host interface", 6:"AXI link layer",
            7:"Electrical limits", 8:"Test and debug", 9:"Reliability", 10:"Packaging",
            11:"Firmware and software", 12:"Security"}
REVIEW = {
    "p060.b01.s01":"Check whether the introduction adds a write error rule.",
    "p062.t01.r04":"Check the temporary block response during recovery.",
    "p062.t01.r05":"Confirm how to handle reserved status values.",
    "p062.t01.r06":"Decide which vendor status values apply.",
    "p080.b02.s06":"Review the interoperability context across vendors.",
    "p081.t01.r02":"Check whether this row only labels limits and recommended values.",
    "p084.t01.r02":"Check whether this row only labels decimal places.",
    "p106.b01.s03":"Check how the workload affects the endurance rating.",
    "p106.b02.s02":"Identify which lifetime assumptions the design needs.",
    "p109.b01.s03":"Check the die-to-die microbump ESD requirement.",
    "p109.b01.s04":"Identify applicable chip-to-chip microbump ESD tests.",
    "p109.b02.s01":"Check whether this paragraph only defines abbreviations.",
    "p123.b03.s01":"Check which requests the device blocks during recovery."
}


def reference(value):
    if value == "Table 2, 4":
        return "Tables 2 and 4"
    return value if value.startswith("Table") else "§" + value


def outputs(root, db, table):
    def export(query):
        out = io.StringIO()
        writer = csv.writer(out, lineterminator="\n")
        cursor = db.execute(query)
        writer.writerow(col[0] for col in cursor.description)
        writer.writerows(cursor)
        return out.getvalue()

    folder = root / "wiki"
    url = db.execute("select url from document where id='HBF'").fetchone()[0]
    meta = dict(db.execute("select key,value from metadata"))
    ledger = json.loads((root / "data/hbf_checks.json").read_text())["ledger"]
    features = db.execute("""select id,title,expectation,f.reference,baseline,tested,checks,source_entries
        from hbf_requirements join hbf_feature f on f.requirement=id order by f.rowid""").fetchall()
    totals = Counter(x[4] for x in features)
    states = dict(db.execute("select state,count(*) from hbf_check group by state"))
    chapters = db.execute("""select cast(section as integer),count(*),sum(linked>0)
            from hbf_inventory group by 1 order by 1""").fetchall()
    todo = db.execute("select id,page,section from hbf_inventory where linked=0 order by page,id").fetchall()
    if set(REVIEW) != {r[0].removeprefix("HBF07.") for r in todo}:
        raise ValueError("Review notes need updating for unlinked HBF items")
    linked = sum(x[2] for x in chapters)
    total = sum(x[1] for x in chapters)
    if ledger["candidate"] != total:
        raise ValueError("HBF ledger and source totals disagree")
    guide = [
        "# What does the HBF stack need to do?",
        f"[Open the dashboard](../index.html#req/need/rate) · [OCP HBF v0.7.0, 3 August 2026]({url}) · [How to use the wiki](guide.md)",
        "The host should be able to read from 16 independent channels at once. If one channel resets, the other 15 should keep working. Firmware needs to know when each channel is ready, which reads it can trust and how to recover after an error.",
        "## How did we get from the PDF to a design requirement?",
        "We imported the project’s existing HBF extraction ledger and checked it against the recorded PDF and text hashes. The ledger identifies source entries by document, page and location. The project defines its 50 features in `ontology/hbf_requirements.toml`. Its RTL reviewers wrote the detailed checks. OCP does not assign these project IDs or test results.",
        "For example, search the local source viewer for `HBF07.p016.t01.r09`. It points to Table 2 on page 16. Follow [need/rate](../index.html#req/need/rate) to see the project target. Open [the stack throughput check](../index.html#hbf/rate_589_2) to see what still needs proof.",
        "## Can the stack deliver 3.072 TB/s?",
        "**The specification gives a maximum. The project asks whether we can sustain it.** Table 4 (source entry `HBF07.p016.t03.r05`) lists 3.072 TB/s as the maximum user bandwidth for speed grade 3. The project sets that figure as its acceptance threshold for simultaneous reads.",
        "We still need a sustained read test across all 16 channels. Table 2 on page 16 gives a raw rate of 256 GB/s per channel at 32 GT/s over 64 lanes. At 75% efficiency, that leaves **192 GB/s of useful data per channel**, or **3,072 GB/s across the stack**. The project uses decimal TB/s from Table 2. The feature list on page 15 uses TiB/s, so the units need clarification.",
        "One check covers the adapter’s raw rate. Two checks rely on older runs, and the full stack test lacks enough evidence. The next run should count each completed byte once, over the same interval on every channel.",
        "## What should we test first?",
        "- **Start each channel safely.** Check power, reset and link training before allowing traffic. Reset one channel while the others transfer data. See [startup](../index.html#req/need/power_up), [soft reset](../index.html#req/need/soft_reset) and [UCIe](../index.html#req/need/ucie).",
        "- **Return the correct page.** Keep reads between 64 bytes and 4 KiB, in 64-byte steps, within a single 4 KiB page. Check what happens when a page moves during a retry. See [read size](../index.html#req/need/read_sizes), [error correction](../index.html#req/need/ecc) and [read status](../index.html#req/need/read_status).",
        "- **Tell firmware what happened.** Check the response type before decoding a number. A read that returns [0x4](../index.html#fault/ST_UECC) reports unusable data. A write that returns [0x4](../index.html#fault/C_LIMIT) has hit the limit on unfinished writes.",
        "## Where the design stands",
        f"The project groups HBF behavior into **{len(features)} requirements**. In the baseline review, **{totals['pass']} passed**, {totals['gap']} need more evidence, {totals['blocked']} are blocked and {totals['deferred']} are deferred. The five blockers concern startup, reset, link operation, error correction and read status. A later test can narrow a problem without closing the original review.",
        f"The RTL review tracks **{sum(states.values())} smaller checks**. {states['tested']} have test evidence for that review, {states['older']} need a rerun, {states['weak']} have limited evidence, {states['no test']} have no test and {states['no result']} have no result. A feature can depend on several checks. Passing one check does not establish compliance.",
        "[Download requirements](hbf-requirements.csv) · [Download detailed checks](hbf-checks.csv) · [Download source links](hbf-sources.csv)",
        "## All 50 requirements",
        "Open a requirement to see its registers, tests and physical blocks. Source entries count distinct rows linked to each feature. The last column counts checks with test evidence in the RTL review. A dash means the review assigned no detailed checks.",
        table(["What to verify", "HBF reference", "Source entries", "Baseline", "Current results"],
              ((f"[{title}](../index.html#req/{key})", reference(ref), sources, RESULTS[state], f"{tested} of {count}" if count else "—")
               for key,title,_,ref,state,tested,count,sources in features)),
        "### Why do two features show zero source entries?",
        "The baseline links 48 of 50 features to individual source IDs. The other two have PDF references and project tests. We kept the original mapping so the missing links stay visible.",
        "- [Interrupts](../index.html#req/need/irq) refer to the device IRQ signal in Table 11 on page 55. The ledger treated that row as a duplicate of a host-side entry on page 54. The signal definition alone does not specify all five interrupt tests.",
        "- [Orderly shutdown](../index.html#req/need/stop) refers to sections 5.9.2.3, 5.9.2.4 and 7.6. The ledger assigns the enable and shutdown status rows on page 72 to register access. The project checks for shutdown also cover data recovery.",
        "## How much of the specification did we review?",
        f"The review covered {sum(ledger.values()):,} items in the HBF PDF. After setting aside {ledger['exclude']} items and {ledger['duplicate']} duplicates, the team kept **{total:,} source entries**. They include table rows, limits, recommendations and background. The count includes entries filed under UCIe when they come from the HBF PDF.",
        f"**{linked:,} entries link to at least one design requirement** across the SoC. The remaining {len(todo)} need a decision on how to classify them. A link tells you where to look for a test. It says nothing about the outcome.",
        "Of the linked entries, 1,114 point to one or more HBF features. The other 12 point only to requirements in other design areas. The review kept 573 table rows, 202 descriptions of behavior, 142 constraints, 79 entries with explicit wording, 66 conditions, 63 parameters and 14 recommendations.",
        table(["Chapter", "Topic", "Source entries", "Linked"], ((ch, CHAPTERS[ch], n, done) for ch,n,done in chapters)),
        "### Which entries still need a decision?",
        table(["Source ID", "Section", "Review question"], ((k,section,REVIEW[k[6:]]) for k,_,section in todo)),
        "## How to reproduce the numbers",
        f"This is the {meta['updated']} snapshot. The baseline uses design review `{meta['review'][:12]}`. The detailed checks use the separate RTL review recorded in the [lab notes in Korean](lab.md). These are project interpretations. The PDF governs the specification.",
        "A local installation with the source material can open `.local/hbf/index.html` to search the extracted wording and jump to the original page. In the database, join `hbf_check.requirement` to `hbf_requirements.id`. For source entries, join `hbf_source.id` to `candidate_link.source_id`. These links can lead to more than one design area. PDF pages and line numbers refer to the pinned document and its local text export.",
        "```sh\npython3 tools/status.py hbf\npython3 tools/status.py hbf need/rate\npython3 tools/status.py hbf HBF07.p062.t01.r04\n```"
    ]
    return {folder/"HBF.md":"\n\n".join(guide)+"\n",
            folder/"hbf-requirements.csv":export("select * from hbf_requirements order by id"),
            folder/"hbf-checks.csv":export("select * from hbf_check order by line,id"),
            folder/"hbf-sources.csv":export("select * from hbf_inventory order by page,id")}

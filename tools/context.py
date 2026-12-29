#!/usr/bin/env python3
"""Retrieve the SoC review context for an ID, register, source entry or physical block."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]


def collect(db, key, full=False):
    cursor = db.cursor()
    cursor.row_factory = sqlite3.Row

    def rows(sql, *args):
        return [dict(r) for r in cursor.execute(sql,args)]

    def citations(subject):
        return rows("select locator,label,url from basis_link where subject=? order by rowid",subject)

    ids = rows("""select id from requirement where ?1 in (id, ip, verification, ard, soc, subsystem)
        union select r.id from requirement r join basis_link b on b.subject in (r.ard,r.subsystem,r.ip)
              where b.locator=?1
        union select requirement from register_link where reg=upper(?1)
        union select requirement from response where name=upper(?1)
        union select requirement from hbf_check where id=?1
        union select requirement from candidate_link where source_id=?1
        union select requirement from section_link where section=ltrim(?1,'§')
        union select id from trace where ?1 in (physical_id,block) order by id""",key)
    entries = rows("select * from hbf_inventory where id=?",key)
    if not ids and not entries:
        raise ValueError("No matches for "+key)
    context = {"query":key, "snapshot":dict(db.execute("select key,value from metadata")),
               "citation_matches":rows("select * from basis_link where locator=? order by subject",key),
               "source_match":entries, "goals":{}, "subsystems":{}, "requirements":[]}
    for match in ids:
        k = match["id"]
        item = rows("""select r.id,r.domain,e.title,e.expectation,r.scope,r.implementation,
            r.verification_status,r.hbf_review,n.note as review_note,r.ard,r.soc,r.subsystem,r.ip,
            r.verification,r.source_ref,r.target,f.reference as hbf_reference
            from requirement r join requirement_en e using(id) left join review_en n using(id)
            left join hbf_feature f on f.requirement=r.id where r.id=?""",k)[0]
        item["architecture"] = rows("""select id,title,expectation from architecture_en
            where id in (?,?) order by id""",item["soc"],item["subsystem"])
        ard, ss = item["ard"], item["subsystem"]
        if ard not in context["goals"]:
            goal = rows("select * from architecture_goal where ard=?",ard)[0]
            context["goals"][ard] = dict(goal,sources=citations(ard))
        if ss not in context["subsystems"]:
            plan = rows("select * from subsystem_plan where subsystem=?",ss)[0]
            context["subsystems"][ss] = dict(plan,sources=citations(ss))
        item["sources"] = citations(item["ip"])
        item["pages"] = [f"wiki/trace/{item[level]}.md" for level in ("ard","soc","subsystem","ip","verification")]
        item["physical_design"] = rows("""select t.physical_id,t.block,e.title,t.stage,t.historical_stage,
                e.note as review_note,n.page,h.run as historical_run,h.frequency as historical_frequency,
                h.violations as historical_violations,h.report_url from trace t join layout_en e using(block)
                join node n on n.id=t.physical_id join layout_history h on h.id=t.physical_id
                where t.id=? order by t.block""",k)
        item["firmware_registers"] = rows("""select l.reg,printf('0x%03X',g.byte_offset) as offset,e.summary
                from register_link l join register g on g.name=l.reg join register_en e on e.name=l.reg
                where l.requirement=? order by g.byte_offset""",k)
        item["responses"] = rows("""select r.space,r.code,r.info,r.name,e.action from response r
                join response_en e using(name) where r.requirement=? order by r.name""",k)
        sources = rows("""select s.id,s.page,s.section,c.relation from candidate_link c
                join hbf_source s on s.id=c.source_id where c.requirement=? order by s.id,c.relation""",k)
        item["hbf_source_pages"] = sorted({s["page"] for s in sources})
        item["hbf_source_ids"] = [s["id"] for s in sources]
        item["hbf_check_counts"] = dict(db.execute("""select state,count(*) from hbf_check
                where requirement=? group by state""",(k,)))
        item["ucie_sections"] = rows("""select s.id,s.first_page,s.last_page,e.title from section_link l
                join ucie_section s on s.id=l.section join ucie_topic_en e on s.source_prefix=e.prefix
                where l.requirement=? order by s.rowid""",k)
        item["profiles"] = rows("""select p.id,p.name from profile_link l join profile_en p on p.id=l.profile
                where l.requirement=? order by p.id""",k)
        if full:
            item["source_links"] = sources
            item["rtl"] = rows("select path,line from source_line where requirement=? order by path,line",k)
            item["hbf_checks"] = rows("select * from hbf_check where requirement=? order by line,id",k)
            item["evidence"] = rows("select * from evidence where requirement=? order by rowid",k)
        context["requirements"].append(item)
    if entries or any(i["hbf_source_ids"] or i["hbf_reference"] for i in context["requirements"]):
        context["hbf_document"] = rows("select * from document where id='HBF'")[0]
    return context


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key")
    parser.add_argument("--full",action="store_true",help="Include check conditions, source mappings, RTL locations and test records")
    args = parser.parse_args()
    with closing(sqlite3.connect((ROOT/"db/soc.sqlite").as_uri()+"?mode=ro",uri=True)) as db:
        try:
            print(json.dumps(collect(db,args.key,args.full),ensure_ascii=False,indent=2))
        except ValueError as error:
            parser.error(str(error))

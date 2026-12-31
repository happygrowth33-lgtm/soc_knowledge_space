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

    def rows(sql, *args, **named):
        if args and named:
            raise ValueError("Use either positional or named SQL parameters")
        return [dict(r) for r in cursor.execute(sql,named or args)]

    def citations(subject):
        return rows("select locator,label,url from basis_link where subject=? order by rowid",subject)

    def design_context(k, domain, ip):
        status = rows("""select link_state,design_impl,design_result,approval,proposed_owner,activity,
            next_action,verification_plan,external_task,lab,design_graph,feature_diff,check_diffs,
            passed,conditions from sdd_status where id=?""", k)[0]
        status["report"] = f"wiki/sdd/{domain}.md#{ip.lower()}"
        if status["link_state"]=="proposal":
            return status
        status["paths"] = rows("select * from sdd_path where id=? order by role,subsystem", k)
        status["operations"] = rows("select * from sdd_operation where id=? order by step",k)
        status["issues"] = rows("select * from sdd_issue where id=? order by issue_id,condition_id", k)
        status["guides"] = rows("select * from sdd_fw join sdd_guide using(guide) where id=? order by guide",k)
        status["symbols"] = rows("select * from sdd_symbol where id=? order by symbol", k)
        if full:
            status["inputs"] = rows("""select distinct i.* from sdd_input i join sdd_input_ard using(name)
                    join sdd_path using(ard) where id=? order by name""", k)
            status["acceptance"] = rows("select * from sdd_condition where id=? order by condition_id",k)
            status["differences"] = rows("select * from sdd_check_diff where id=? order by check_id",k)
            status["files"] = rows("select * from sdd_source where id=? order by path,line", k)
            status["layout_links"] = rows("select * from sdd_layout where id=? order by path,block", k)
            for guide in status["guides"]:
                guide["steps"] = rows("select * from sdd_instruction where guide=? order by seq",guide["guide"])
                guide["symbols"] = [s["symbol"] for s in rows(
                    "select symbol from sdd_guide_symbol where guide=? order by symbol",guide["guide"])]
        return status


    ids = rows("""select id from requirement where :key in (id, ip, verification, ard, soc, subsystem)
        union select r.id from requirement r join basis_link b on b.subject in (r.ard,r.subsystem,r.ip)
              where b.locator=:key
        union select requirement from ma_allocation where plan=:key
        union select requirement from eng_lookup where key=:key
        union select requirement from eng_gds_trace where :key in (archive,gds_sha256,def_sha256)
        union select m.requirement from rtl_requirement m join eng_parent_model p using(version)
              join eng_member a on a.archive=p.archive and a.path=p.netlist
              join rtl_version v on v.id=m.version
              where :key in (p.generation,p.block,p.archive,a.sha256,v.files_sha256)
        union select m.requirement from rtl_requirement m join rtl_file f using(version)
              where :key in (f.path,f.sha256) and f.version in (
                 select version from eng_parent_model union select version from eng_parent_synthesis
                 union select version from eng_eco11_regression union select version from eng_retry_isolation)
        union select m.requirement from rtl_requirement m join eng_parent_synthesis p using(version)
              join rtl_version v on v.id=p.version
              where :key in (p.build,p.block,p.archive,p.prefix,p.recipe,p.netlist_sha256,v.files_sha256)
        union select s.requirement from eng_build_scope s join eng_parent_inputs p using(build)
              where :key in (p.sha256,p.placement_sha256)
        union select s.requirement from eng_build_scope s join eng_parent_macro_timing p using(build)
              join eng_member m on m.archive=p.archive and m.path=p.liberty
              where :key in (p.master,p.liberty,m.sha256)
        union select s.requirement from eng_build_scope s join eng_parent_repair p using(build)
              join eng_parent_connectivity c using(build) join eng_member m on m.archive=p.archive and m.path=p.evidence
              where :key in (p.source_def,p.result_def,p.archive,p.evidence,m.sha256,c.endpoints_sha256)
        union select s.requirement from eng_build_scope s join eng_parent_spread p using(build)
              join eng_member m on m.archive=p.archive and m.path in (p.before_placement,p.after_placement)
              where :key in (m.path,m.sha256)
        union select m.requirement from rtl_requirement m join eng_eco11_regression t using(version)
              left join eng_eco11_plane_latency l using(attempt)
              where :key in (t.attempt,t.archive,t.log,t.xml,t.result,t.checker_sha256,t.source_sha256,l.trace)
        union select m.requirement from rtl_requirement m join eng_retry_isolation t using(version)
              where :key in (t.attempt,t.archive,t.trace,t.trace_sha256,t.read_log,t.read_xml,t.plane_sha256)
        union select s.requirement from eng_fpga_implementation f
              join eng_attempt a on a.id=f.job join eng_build_scope s using(build)
              join rtl_build b using(build) join eng_member m on m.archive=f.archive and m.path=f.manifest
              where :key in (f.archive,f.manifest,m.sha256,a.input_sha256,a.proof_sha256,a.log_path,a.log_sha256,
                             json_extract(b.configuration,'$.recovery_sha256'),json_extract(b.configuration,'$.seeds_sha256'))
        union select s.requirement from eng_build_scope s join eng_fpga_trial f using(build)
              join eng_build b on b.id=f.build join eng_member m on m.archive=f.archive and m.path=f.summary
              where :key in (f.archive,f.summary,m.sha256,b.digest)
        union select m.requirement from rtl_requirement m join eng_eco11_stress t using(version)
              where :key in (t.attempt,t.archive,t.log,t.xml,t.binary_sha256)
        union select s.requirement from eng_build_scope s join eng_adapter_stream a using(build)
              where :key in (a.archive,a.member,a.sha256,a.gds_sha256,a.def_sha256,a.routed_v_sha256,
                             a.manifest,a.deck,a.connectivity,a.markers)
        union select s.requirement from eng_build_scope s join eng_adapter_rule r using(build)
              where r.rule=:key
        union select s.requirement from eng_build_scope s join eng_adapter_tree t using(build)
              where t.net=:key
        union select s.requirement from eng_build_scope s join eng_adapter_path p using(build)
              join eng_member m on m.archive=p.archive and m.path=p.path_report
              where :key in (p.path_report,m.sha256,p.startpoint,p.endpoint)
        union select s.requirement from eng_build_scope s join eng_adapter_hold h using(build)
              join eng_member m on m.archive=h.archive and m.path in (h.proof,'layout/m4.json','layout/interface.json')
              where :key in (h.archive,h.digest,m.path,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_route d using(build)
              join eng_member m on m.archive=d.archive and m.path in (d.evidence,d.gds)
              where :key in (d.archive,d.evidence,d.gds,d.gds_sha256,d.mapped_sha256,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_corner c using(build)
              join eng_member m on m.archive=c.archive and m.path in (c.log,c.spef,c.constraints)
              where :key in (m.path,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_replay t using(build)
              join eng_member m on m.archive=t.archive and m.path in (t.log,t.netlist)
              where :key in (t.archive,t.log,t.netlist,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_controller t using(build)
              join eng_member m on m.archive=t.archive and m.path in (t.log,t.vectors,t.evidence)
              where :key in (t.archive,m.path,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_restart r using(build)
              join eng_member m on m.archive=r.archive and m.path=r.recipe
              where :key in (r.source_archive,r.checkpoint,r.checkpoint_sha256,r.archive,r.recipe,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_equivalence e using(build)
              join eng_member m on m.archive=e.archive and m.path in (e.proof,e.miter,e.patch)
              where :key in (e.archive,m.path,m.sha256)
        union select s.requirement from eng_directory_probe p join eng_attempt a on a.id=p.job
              join eng_build_scope s on s.build=a.build join rtl_build b on b.build=a.build
              join eng_member m on m.archive=p.archive and (m.path in (p.xsim,p.events,p.summary)
                   or m.sha256 in (json_extract(b.configuration,'$.grants'),json_extract(b.configuration,'$.records'),
                                   json_extract(b.configuration,'$.monitor'),json_extract(b.configuration,'$.fault_log')))
              where :key in (p.archive,m.path,m.sha256)
        union select s.requirement from eng_build_scope s join eng_directory_input_path p using(build)
              join eng_member m on m.archive=p.archive and m.path=p.report
              where :key in (p.archive,p.port_group,p.startpoint,p.endpoint,p.report,m.sha256)
        union select s.requirement from eng_build_scope s join eng_parent_power_report p using(build)
              where :key in (p.report,p.sha256)
        union select s.requirement from eng_build_scope s join eng_adapter_extraction e using(build)
              where :key in (e.archive,e.spef,e.log)
        union select s.requirement from eng_build_scope s join eng_parent_history h using(build)
              where :key in (h.build,h.recipe,h.build_sha256,h.archive,h.netlist_sha256,h.restart_sha256)
        union select r.requirement from eng_parent_regression_scope r join eng_parent_test_history t using(attempt)
              where :key in (t.attempt,t.checker_sha256,t.trace_sha256,t.nand_sha256)
        union select m.requirement from rtl_requirement m join eng_parent_test_history t using(version)
              where :key in (t.attempt,t.checker_sha256,t.trace_sha256,t.nand_sha256)
        union select r.requirement from eng_candidate_layout c join eng_candidate_parent p using(revision)
              join rtl_requirement r using(version) join eng_member m on m.archive=c.archive and m.path=c.member
              where :key in (c.revision,c.archive,c.member,m.sha256)
        union select requirement from eng_upper_scope join eng_upper_revision using(revision)
              where :key in (revision,archive,member,sha256,def_sha256,additions_sha256)
        union select s.requirement from eng_upper_scope s join eng_upper_movement r using(revision)
              join eng_upper_revision u using(revision) join eng_member m on m.archive=u.archive
                and m.sha256 in (r.removed_sha256,r.retained_def,r.movement_sha256,r.diagnosis_sha256)
              where :key in (m.path,m.sha256)
        union select requirement from eng_channel_scope where :key in (channel,sha256,archive)
        union select s.requirement from eng_integration_scope s join eng_integration a using(revision)
              where :key in (a.revision,a.sha256,a.member,a.archive)
        union select s.requirement from eng_integration_scope s join eng_parent_status p using(revision)
              where :key in (p.layout_sha256,p.def_sha256,p.netlist_sha256,p.layout_archive,p.guide_archive)
        union select c.requirement from eng_channel_scope c join eng_channel_pin_eco p using(top)
              where :key in (p.gds_archive,p.gds_sha256,p.def_sha256)
        union select c.requirement from eng_channel_scope c join eng_channel_grt g using(top)
              where :key in (g.archive,g.trial)
        union select 'need/ecc' from eng_die_assembly where :key in (top,sha256,archive,'hbf_ecc_dec')
        union select requirement from eng_grid_history join eng_build_scope using(build) where archive=:key
        union select requirement from register_link where reg=upper(:key)
        union select requirement from response where name=upper(:key)
        union select requirement from hbf_check where id=:key
        union select requirement from candidate_link where source_id=:key
        union select requirement from section_link where section=ltrim(:key,'§')
        union select requirement from requirement_run where :key=id
        union select requirement from fpga_evidence where :key=probe
        union select requirement from linked_trial where :key in (block,name)
        union select id from trace where :key in (physical_id,block) order by id""",key=key)
    # A bare ECO number identifies the layout. Prefix it with checkout: for the RTL observation.
    checkout_matches = []
    if key.startswith("checkout:") or not ids:
        capture = key.removeprefix("checkout:")
        checkout_matches = rows("""select c.*,count(f.path) as files from eng_parent_checkout c
             join eng_parent_checkout_file f using(capture) where :capture in (c.capture,c.digest)
             group by c.capture order by c.capture""",capture=capture)
        if checkout_matches:
            ids = rows("""select distinct r.requirement as id from eng_parent_checkout_summary s
                 join eng_parent_checkout c using(capture) join rtl_requirement r using(version)
                 where :capture in (c.capture,c.digest) order by id""",capture=capture)
    # Identical strings such as SS-QUAL can represent different subsystem allocations.
    # Keep local lookups stable and explicitly scope reverse queries to the design tree.
    if key.startswith("gds:") or not ids:
        ids = rows("""select id from sdd_path where :key in (id,ard,soc,subsystem)
            union select id from sdd_operation where :key in (step,operation)
            union select id from sdd_symbol where symbol=:key collate nocase
            union select id from sdd_fw where guide=:key
            union select id from sdd_issue where issue_id=:key
            union select id from sdd_condition where condition_id=:key
            union select id from v8_impact where path=:key
            union select id from v8_result where :key in (path,test,run)
            union select id from sdd_source where path=:key
            union select id from sdd_layout where block=:key
            union select id from sdd_evidence where :key in (test,run)
            order by id""", key=key.removeprefix("gds:"))
    entries = rows("select * from hbf_inventory where id=?",key)
    incoming=rows('select * from sync_requirement where id=?', key)
    scope = {"PPA":None,"PPA-compute":"compute","PPA-base":"base"}
    physical = rows("select * from ppa_block_status where ? in (block,design_key,target)",key)
    if not ids and not entries and not incoming and not physical and key not in scope:
        raise ValueError("No matches for "+key)
    context = {"query":key, "snapshot":dict(db.execute("select key,value from metadata")),
               "citation_matches":rows("select * from basis_link where locator=? order by subject",key),
               "source_match":entries, "goals":{}, "subsystems":{}, "requirements":[]}
    context["sync_snapshot"] = rows("select * from sync_snapshot")[0]
    if checkout_matches:
        context["checkout_matches"] = checkout_matches
    if physical or key in scope:
        die = scope.get(key)
        block = physical[0]["block"] if physical else None
        inventory = context["physical_inventory"] = {
            "source":rows("select * from ppa_package")[0],
            "package":rows("select * from ppa_package_totals")[0],
            "dies":rows("select * from ppa_die_totals where :die is null or die=:die order by die",die=die),
            "memory":rows("select * from ppa_memory_totals where :die is null or die=:die order by die",die=die),
            "exclusions":rows("select * from ppa_exclusion order by name"),
            "blocks":rows("""select * from ppa_inventory where (:die is null or die=:die)
                      and (:block is null or block=:block) order by die,die_cells desc""",die=die,block=block),
            "gaps":rows("select * from ppa_gap_estimate where :die is null or die=:die order by id",die=die),
        }
        if physical:
            inventory["layout"]=physical[0]
            inventory["phases"]=rows("select * from ppa_stage where block=? order by phase",block)
            inventory["corners"]=rows("select * from ppa_corner where block=? order by corner",block)
            inventory["parent_context"]=rows("select * from ppa_parent_context where block=? order by parent,requirement",block)
            inventory["links"]=rows("select * from ppa_link where block=? order by requirement,rtl",block)
        elif die is None:
            inventory["reference_only"]=rows("select * from ppa_unplaced order by block")
    if incoming:
        context["sync_requirement"]=incoming[0]
        context["versions"]=rows("select * from sync_version where id=? order by repo,version",key)
        context["mappings"]=rows("select * from sync_mapping where id=? order by relation,target",key)
        context["db_differences"]=rows("select * from sync_difference where id=?",key)
    context["v8_revisions"] = rows("select * from v8_revision order by repo")
    context["unmapped_changes"] = rows("select * from v8_unmapped order by repo,path")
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
        item["microarchitecture"] = rows("""select m.*,a.role,a.basis,n.page from ma_allocation a
            join micro_architecture m on m.id=a.plan join node n on n.id=m.id
            where a.requirement=? order by a.role,m.id""", k)
        item["engineering_trace"] = rows("select * from ma_trace where requirement=? order by role,plan", k)
        item["sdd"] = design_context(k,item["domain"],item["ip"])
        item["sources"] = citations(item["ip"])
        v8 = rows("select * from v8_status where id=?",k)[0]
        v8["changes"] = rows("select * from v8_impact where id=? order by repo,path,kind",k)
        v8["results"] = rows("select * from v8_result where id=? order by repo,path,test",k)
        if full:
            v8["missing_tests"] = rows("select * from v8_pending where id=? order by condition_id,run,test",k)
        item["revalidation"] = v8
        item["followup"] = rows("select * from blocker_review where id=?",k)
        item["release"] = rows("select * from eng_release_trace where id=?",k)[0]
        item["rtl_versions"] = rows("""select v.*,m.basis from rtl_requirement m join rtl_version v on v.id=m.version
                where m.requirement=? order by v.label""",k)
        item["engineering_changes"] = rows("""select t.*,d.status as gate_status from eng_eco_trace t
                join eng_review d using(eco) where requirement=? order by t.eco""",k)
        item["lessons"] = rows("select * from eng_lesson_trace where requirement=? order by lesson",k)
        item["power"] = rows("select * from eng_power_by_requirement where requirement=? order by record_key",k)
        item["grid"] = rows("""select g.* from eng_grid g join eng_build_scope s using(build)
                            where s.requirement=? order by build,corner""",k)
        item["p0"]=rows("""select p.* from eng_p0 p join eng_build_scope s using(build)
                          where s.requirement=? order by build""",k)
        if rows("select 1 from eng_channel_scope where requirement=?", k):
            item["channel_layout"]=rows("select * from eng_channel_layout")[0]
            item["integration"]=rows("select * from eng_integration order by revision")
            item["parent_stages"]=rows("select * from eng_parent_status order by revision,block")
            if full:
                item["parent_timing"]=rows("select * from eng_parent_corner order by revision,block,corner")
                item["parent_trials"]=rows("select * from eng_parent_trial order by revision,trial")
                item["channel_grt"]=rows("select * from eng_channel_grt order by trial")
                item["channel_pins"]=rows("select * from eng_channel_pin_eco order by moved")
                item["channel_ss"]=rows("select * from eng_channel_ss order by trial")
                item["channel_iterations"]=rows("select * from eng_channel_iteration order by trial")
                item["channel_contacts"]=rows("select * from eng_channel_contacts order by net_count desc")
                item["channel_stops"]=rows("select * from eng_channel_stop order by trial")
        if ss=='SS-ECC':
            item["die_assembly"]=rows("select * from eng_die_assembly")[0]
            item["die_assembly"]["missing"]=json.loads(item["die_assembly"]["missing"])
            item["die_assembly"]["components"]=rows("select * from eng_die_component order by cell")
            if full:
                item["die_assembly"]["memory"]=rows("select * from eng_die_ram order by cell")
        item["parent_pnr"]=rows("""select h.build,h.build_sha256,h.label,h.version,h.files_sha256,h.block,h.batch,
                 h.arm,h.iterations as extra_iterations,h.replay_of,h.parent,
                 h.stage,h.status,h.mapped_cells,h.std_cells,h.overflow,h.ss_setup_ps,h.ss_hold_ps,h.ff_setup_ps,
                 h.ff_hold_ps,h.timing_basis,h.archive,h.netlist_sha256,h.recipe,h.restart_stage,h.restart_sha256,
                 l.start_reason,l.matched_rtl_baseline,l.in_candidate,i.mapped_by
                 from eng_parent_history h join eng_build_scope s using(build) join eng_parent_lineage l using(build)
                 left join eng_parent_inputs i using(build)
                 where s.requirement=? order by h.build""",k)
        item["upper_revisions"]=rows("""select u.* from eng_upper_revision u join eng_upper_scope s using(revision)
                 where s.requirement=? order by revision""",k)
        item["upper_movement"]=rows("""select r.*,u.archive,u.added_vias as inserted_vias,
                 u.added_vias-r.retired_vias as net_via_change,u.wire_um as inserted_wire_um,
                 round(u.wire_um-r.retired_wire_um,3) as net_wire_change_um
                 from eng_upper_movement r join eng_upper_revision u using(revision) join eng_upper_scope s using(revision)
                 where s.requirement=:req order by r.revision""",req=k)
        item["directory_routes"]=rows("""select d.*,p.sha256 as plane_sha256,m.sha256 as evidence_sha256,
                 g.sha256 as member_sha256,y.period_ps as target_period_ps
                 from eng_directory_status d join eng_build_scope s using(build)
                 join eng_parent_synthesis y on y.build=d.build and y.version=d.version and y.netlist_sha256=d.mapped_sha256
                 join eng_member m on m.archive=d.archive and m.path=d.evidence
                 join eng_member g on g.archive=d.archive and g.path=d.gds
                 left join rtl_file p on p.version=d.version and p.path='rtl/hbf/hbf_rd_plane.sv'
                 where s.requirement=:req order by d.build""",req=k)
        # The probe references the directory's input RTL. Only the FPGA build establishes board scope.
        item["directory_probes"]=rows("""select p.job,a.build as fpga_build,b.version as fpga_version,
                 b.build_sha256 as fpga_build_sha256,p.build as directory_build,d.version as directory_version,
                 d.build_sha256 as directory_build_sha256,p.shared_rtl_files,
                 p.planes,p.seeds,p.check_steps,p.directed_cases,p.contended_cases,p.simulated_senses,
                 a.outcome as board_outcome,a.input_sha256 as image_sha256,a.proof_sha256 as signatures_sha256,
                 a.log_path as board_log,a.log_sha256 as board_log_sha256,a.restored,a.notes,
                 p.archive,p.xsim,x.sha256 as xsim_sha256,p.events,e.sha256 as events_sha256,
                 p.summary,m.sha256 as summary_sha256,
                 json_extract(b.configuration,'$.monitor') as monitor_sha256,
                 json_extract(b.configuration,'$.grants') as simulated_grants_sha256,
                 json_extract(b.configuration,'$.records') as records_sha256,
                 json_extract(b.configuration,'$.fault_log') as fault_log_sha256
                 from eng_directory_probe p join eng_attempt a on a.id=p.job
                 join eng_build_scope s on s.build=a.build join rtl_build b on b.build=a.build
                 join rtl_build d on d.build=p.build
                 join eng_member x on x.archive=p.archive and x.path=p.xsim
                 join eng_member e on e.archive=p.archive and e.path=p.events
                 join eng_member m on m.archive=p.archive and m.path=p.summary
                 where s.requirement=:req order by p.job""",req=k)
        if full:
            item["directory_probe_files"]=rows("""select p.job,a.build as fpga_build,p.build as directory_build,
                 f.path,f.sha256 from eng_directory_probe p join eng_attempt a on a.id=p.job
                 join eng_build_scope s on s.build=a.build join rtl_build b on b.build=a.build
                 join rtl_build d on d.build=p.build join rtl_file f on f.version=b.version
                 join rtl_file g on g.version=d.version and g.path=f.path and g.sha256=f.sha256
                 where s.requirement=:req order by p.job,f.path""",req=k)
            item["directory_corners"]=rows("""select c.*,l.sha256 as log_sha256,p.sha256 as spef_sha256,
                 m.sha256 as constraints_sha256 from eng_directory_corner c join eng_build_scope s using(build)
                 join eng_member l on l.archive=c.archive and l.path=c.log
                 join eng_member p on p.archive=c.archive and p.path=c.spef
                 join eng_member m on m.archive=c.archive and m.path=c.constraints
                 where s.requirement=:req order by c.build,c.period_ps,c.corner""",req=k)
            item["directory_replay"]=rows("""select t.*,m.sha256 as log_sha256,n.sha256 as netlist_sha256
                 from eng_directory_replay t join eng_build_scope s using(build)
                 join eng_member m on m.archive=t.archive and m.path=t.log
                 join eng_member n on n.archive=t.archive and n.path=t.netlist
                 where s.requirement=:req order by t.build,t.scenario""",req=k)
            item["directory_controller"]=rows("""select t.*,l.sha256 as log_sha256,v.sha256 as vectors_sha256,
                 m.sha256 as evidence_sha256 from eng_directory_controller t join eng_build_scope s using(build)
                 join eng_member l on l.archive=t.archive and l.path=t.log
                 join eng_member v on v.archive=t.archive and v.path=t.vectors
                 join eng_member m on m.archive=t.archive and m.path=t.evidence
                 where s.requirement=:req order by t.build,t.batch""",req=k)
            item["directory_restarts"]=rows("""select r.*,m.sha256 as recipe_sha256
                 from eng_directory_restart r join eng_build_scope s using(build)
                 join eng_member m on m.archive=r.archive and m.path=r.recipe
                 where s.requirement=:req order by r.build""",req=k)
            item["directory_equivalence"]=rows("""select e.*,b.version,a.version as previous_version,
                 p.sha256 as proof_sha256,m.sha256 as miter_sha256,d.sha256 as patch_sha256
                 from eng_directory_equivalence e join eng_build_scope s using(build)
                 join rtl_build b on b.build=e.build join rtl_build a on a.build=e.previous
                 join eng_member p on p.archive=e.archive and p.path=e.proof
                 join eng_member m on m.archive=e.archive and m.path=e.miter
                 join eng_member d on d.archive=e.archive and d.path=e.patch
                 where s.requirement=:req order by e.build""",req=k)
            item["directory_input_paths"]=rows("""select p.*,m.sha256 as report_sha256
                 from eng_directory_input_path p join eng_build_scope s using(build)
                 join eng_member m on m.archive=p.archive and m.path=p.report
                 where s.requirement=:req order by p.build,p.port_group,p.corner""",req=k)
            item["upper_ancestry"]=rows("""select u.revision,u.predecessor,d.sha256 as predecessor_sha256
                 from eng_upper_ancestry u join eng_upper_scope s using(revision)
                 join eng_stream_digest d on d.revision=u.predecessor
                 where s.requirement=:req order by u.revision,u.predecessor""",req=k)
            item["upper_movement_files"]=rows("""select r.revision,m.archive,m.path,m.sha256
                 from eng_upper_movement r join eng_upper_scope s using(revision) join eng_upper_revision u using(revision)
                 join eng_member m on m.archive=u.archive
                   and m.sha256 in (r.removed_sha256,r.retained_def,r.movement_sha256,r.diagnosis_sha256)
                 where s.requirement=:req order by r.revision,m.path""",req=k)
            item["upper_pairs"]=rows("""select p.* from eng_upper_pair p join eng_upper_scope s using(revision)
                 where s.requirement=? order by p.revision,p.interface""",k)
            item["physical_deltas"]=rows("""select d.* from eng_parent_physical_delta d
                 join eng_build_scope s using(build) where s.requirement=? order by d.build""",k)
        item["parent_checks"]=rows("""select v.label,c.* from eng_parent_check c join rtl_requirement r using(version)
                 join rtl_version v on v.id=c.version where r.requirement=? order by v.label,c.test""",k)
        item["candidate_layouts"]=rows("""select l.*,v.label,p.build,p.stage,m.sha256 from eng_candidate_parent p
                 join eng_candidate_layout l using(revision) join rtl_requirement r using(version)
                 join rtl_version v on v.id=p.version join eng_member m on m.archive=l.archive and m.path=l.member
                 where r.requirement=? order by v.label""",k)
        if full:
            item["parent_synthesis"]=rows("""select v.label,r.basis,p.* from eng_parent_synthesis p
                 join rtl_requirement r using(version) join rtl_version v on v.id=p.version
                 where r.requirement=? order by p.build""",k)
            item["parent_inputs"]=rows("""select i.* from eng_parent_inputs i join eng_build_scope s using(build)
                 where s.requirement=? order by i.build""",k)
            item["parent_reruns"]=rows("""select r.*,b.label as reference_label,b.version as reference_version,
                 b.build_sha256 as reference_build_sha256,b.netlist_sha256 as reference_netlist_sha256,
                 n.build_sha256,n.netlist_sha256,n.iterations as extra_iterations,
                 b.iterations as reference_extra_iterations,n.parent as resumed_from,t.archive as checkpoint_archive,
                 t.odb as checkpoint_odb,m.sha256 as checkpoint_sha256
                 from eng_parent_rerun r join eng_build_scope s using(build)
                 join eng_parent_history b on b.build=r.reference_run join eng_parent_history n on n.build=r.build
                 left join eng_parent_step t on t.build=n.parent and t.stage=n.restart_stage
                 left join eng_member m on m.archive=t.archive and m.path=t.odb
                 where s.requirement=:req order by r.build""",req=k)
            item["parent_macro_timing"]=rows("""select p.*,m.sha256 as liberty_sha256
                 from eng_parent_macro_timing p join eng_build_scope s using(build)
                 join eng_member m on m.archive=p.archive and m.path=p.liberty
                 where s.requirement=:req order by p.build,p.master""",req=k)
            item["parent_repairs"]=rows("""select p.*,c.signals,c.terminals,c.endpoints_sha256,m.sha256 as evidence_sha256
                 from eng_parent_repair p join eng_build_scope s using(build) join eng_parent_connectivity c using(build)
                 join eng_member m on m.archive=p.archive and m.path=p.evidence
                 where s.requirement=:req order by p.build""",req=k)
            item["parent_spread"]=rows("""select p.*,a.sha256 as before_sha256,b.sha256 as after_sha256
                 from eng_parent_spread p join eng_build_scope s using(build)
                 join eng_member a on a.archive=p.archive and a.path=p.before_placement
                 join eng_member b on b.archive=p.archive and b.path=p.after_placement
                 where s.requirement=:req order by p.build""",req=k)
            item["eco11_regressions"]=rows("""select v.label,r.basis,t.*,l.plane,l.acquired,l.started,
                 l.finished,l.released,l.overhead_cycles,l.bound_cycles,l.trace from eng_eco11_regression t
                 join rtl_requirement r using(version) join rtl_version v on v.id=t.version
                 left join eng_eco11_plane_latency l using(attempt)
                 where r.requirement=? order by t.suite,t.variant,t.seed""",k)
            item["eco11_failures"]=rows("""select f.* from eng_eco11_failure f join eng_eco11_regression t
                 using(attempt) join rtl_requirement r using(version)
                 where r.requirement=? order by f.attempt,f.test""",k)
            item["retry_isolation"]=rows("""select t.*,v.label from eng_retry_isolation t
                 join rtl_requirement r using(version) join rtl_version v on v.id=t.version
                 where r.requirement=? order by t.attempt""",k)
            item["eco11_stress"]=rows("""select v.label,r.basis,t.* from eng_eco11_stress t
                 join rtl_requirement r using(version) join rtl_version v on v.id=t.version
                 where r.requirement=? order by t.seed""",k)
            item["adapter_streams"]=rows("""select a.* from eng_adapter_stream a join eng_build_scope s using(build)
                 where s.requirement=? order by a.build""",k)
            item["adapter_taps"]=rows("""select t.* from eng_adapter_tap t join eng_build_scope s using(build)
                 where s.requirement=:req order by t.build""",req=k)
            item["adapter_rules"]=rows("""select r.* from eng_adapter_rule r join eng_build_scope s using(build)
                 where s.requirement=:req order by r.build,r.rule""",req=k)
            item["adapter_trees"]=rows("""select t.* from eng_adapter_tree t join eng_build_scope s using(build)
                 where s.requirement=:req order by t.build,t.net""",req=k)
            item["adapter_paths"]=rows("""select p.*,m.sha256 as report_sha256 from eng_adapter_path p
                 join eng_build_scope s using(build) join eng_member m on m.archive=p.archive and m.path=p.path_report
                 where s.requirement=:req order by p.experiment,p.build,p.corner""",req=k)
            item["adapter_hold"]=rows("""select h.*,p.sha256 as proof_sha256,m.sha256 as m4_sha256,
                 i.sha256 as interface_sha256 from eng_adapter_hold h join eng_build_scope s using(build)
                 join eng_member p on p.archive=h.archive and p.path=h.proof
                 join eng_member m on m.archive=h.archive and m.path='layout/m4.json'
                 join eng_member i on i.archive=h.archive and i.path='layout/interface.json'
                 where s.requirement=:req order by h.build""",req=k)
            item["parent_power_reports"]=rows("""select p.* from eng_parent_power_report p
                 join eng_build_scope s using(build) where s.requirement=? order by p.build,p.stage,p.corner""",k)
            item["adapter_extraction"]=rows("""select e.*,p.power_warning from eng_adapter_extraction e
                 join eng_build_scope s using(build) left join eng_parent_power_report p
                 on e.build=p.build and e.corner=p.corner and p.stage='extracted'
                 where s.requirement=? order by e.build,e.corner""",k)
            item["parent_regressions"]=rows("""select t.*,s.scope as scenario from eng_parent_test_history t
                 left join eng_parent_regression_scope s on s.attempt=t.attempt and s.requirement=:req
                 where s.requirement is not null or exists (select 1 from rtl_requirement r
                         where r.version=t.version and r.requirement=:req)
                 order by t.label,t.command,t.current""",req=k)
            item["parent_paths"]=rows("""select t.* from eng_parent_timing_path t join eng_build_scope s using(build)
                 where s.requirement=? order by t.build,t.corner""",k)
            item["worktree_review"]=rows("""select w.* from eng_parent_checkout_review w
                 join rtl_requirement r using(version) where r.requirement=? order by w.capture,w.label,w.path""",k)
            item["worktree_summary"]=rows("""select w.*,c.digest as checkout_sha256
                 from eng_parent_checkout_summary w join eng_parent_checkout c using(capture)
                 join rtl_requirement r using(version) where r.requirement=:req order by w.capture,w.label""",req=k)
            item["parent_snapshot"]=rows("""select v.label,s.* from eng_parent_review s join rtl_requirement r using(version)
                 join rtl_version v on v.id=s.version where r.requirement=? order by v.label""",k)
            item["parent_files"]=rows("""select v.label,f.* from eng_parent_change f join rtl_requirement r using(version)
                 join rtl_version v on v.id=f.version where r.requirement=? order by v.label,f.path""",k)
            item["parent_estimates"]=rows("""select e.* from eng_parent_estimate e join eng_build_scope s using(build)
                 where s.requirement=? order by e.build,e.corner""",k)
        item["gds_candidates"]=rows("""select d.* from eng_candidate_delta d join eng_build_scope s using(build)
                             where s.requirement=? order by build""",k)
        item["gds"] = rows("select * from eng_gds_trace where requirement=? order by kind desc,build",k)
        item["builds"] = rows("""select h.* from eng_history h join eng_build_scope s using(build)
                 where s.requirement=? order by h.build""",k)
        # Include explicit controls only for requirements shared by both implementations.
        item["build_controls"]=rows("""select c.build,c.control,c.purpose,b.version,v.label,b.build_sha256,
                 a.version as control_version,w.label as control_label,a.build_sha256 as control_build_sha256,
                 b.version=a.version as same_rtl from eng_build_control c
                 join eng_build_scope s on s.build=c.build
                 join eng_build_scope t on t.build=c.control and t.requirement=s.requirement
                 join rtl_build b on b.build=c.build join rtl_version v on v.id=b.version
                 join rtl_build a on a.build=c.control join rtl_version w on w.id=a.version
                 where s.requirement=:req order by c.build""",req=k)
        if full:
            item["p0_paths"]=rows("""select p.* from eng_p0_path p join eng_build_scope s using(build)
                                     where s.requirement=? order by slack_ps""",k)
            item["gds_changes"]=rows("""select d.* from eng_gds_delta d join eng_build_scope s using(build)
                             where s.requirement=? order by build""",k)
            item["gds_sensitivity"]=rows("""select a.*,case when a.corner='FF' and a.archive not in ('gds-pvt','gds-p0-sta','gds-eco5-sta','gds-eco7-sta')
                             then 'historical mixed FF' else 'aligned' end as library
                             from eng_gds_sweep a join eng_build_scope s using(build)
                             where s.requirement=? order by build,period_ps,corner""",k)
            item["job_attempts"]=rows("""select a.* from eng_attempt a join eng_build_scope s using(build)
                                where s.requirement=? order by started""",k)
            item["coverage"]=rows("""select c.* from eng_coverage c join eng_build_scope s using(build)
                                where s.requirement=? order by build,metric""",k)
            item["archive"]=rows("""select l.build,a.label,a.key,a.generation,a.sha256 from eng_archive a
                join eng_storage_link l on l.archive=a.label join eng_build_scope s using(build)
                where s.requirement=? order by l.build,a.label""",k)
        item["ppa"]=rows("""select * from ppa_inventory where block in
                  (select block from ppa_link where requirement=?) order by die,block""",k)
        item["ppa_parent_context"]=rows("select * from ppa_parent_context where requirement=? order by parent,block",k)
        item["ppa_gap_candidates"]=rows("""select g.*,c.plan from ppa_gap_estimate g
                  join ppa_candidate c on g.id=c.gap where c.requirement=? order by g.id""",k)
        item["ppa_changes"]=rows("select * from ppa_change_trace where requirement=? order by id",k)
        item["experiments"] = rows("select * from requirement_run where requirement=? order by run_date desc,id",k)
        item["fpga"] = rows("select fpga_status,board_runs,builds,strongest_coverage from fpga_status where id=?",k)[0]
        item["fpga_trials"]=rows("""select f.*,b.version,b.build_sha256,e.digest as image_sha256,
             m.sha256 as summary_sha256,(select count(*) from eng_attempt a where a.build=f.build) as board_attempts
             from eng_fpga_trial f join eng_build_scope s using(build) join rtl_build b using(build)
             join eng_build e on e.id=f.build join eng_member m on m.archive=f.archive and m.path=f.summary
             where s.requirement=:req order by f.build""",req=k)
        item["fpga_implementation"]=rows("""select f.*,a.build,b.version,v.label,v.scope,r.basis,
             a.outcome,a.input_sha256,a.proof_sha256,a.log_path,a.log_sha256,a.restored,a.notes,
             p.sha256 as plane_sha256,m.sha256 as manifest_sha256,
             json_extract(b.configuration,'$.recovery_sha256') as recovery_sha256,
             json_extract(b.configuration,'$.seeds_sha256') as seeds_sha256
             from eng_fpga_implementation f
             join eng_attempt a on a.id=f.job join eng_build_scope s using(build)
             join rtl_build b using(build) join rtl_version v on v.id=b.version
             join eng_member m on m.archive=f.archive and m.path=f.manifest
             left join rtl_requirement r on r.version=b.version and r.requirement=s.requirement
             left join rtl_file p on p.version=b.version and p.path='rtl/hbf/hbf_rd_plane.sv'
             where s.requirement=:req order by f.job""",req=k)
        item["fpga"]["evidence"] = rows("select * from fpga_evidence where requirement=? order by run_order desc",k)
        item["physical_trials"] = rows("""select * from linked_trial where requirement=?
            and (selected or name=?) order by block,corner desc""",k,key)
        for trial in item["physical_trials"]:
            trial["period_samples"] = rows("""select period_ps,setup_ps,hold_ps,setup_tns_ps
                from clock_sample where trial=? order by period_ps""", trial["name"])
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

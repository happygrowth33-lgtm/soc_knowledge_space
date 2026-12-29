# Micro Architecture Planning

Open the [plan index](../wiki/microarchitecture/index.md), [English dashboard](../index.html#ma/MA-ATTN) or [SDD tracker](../sdd.html#need/ecc). The **Micro Architecture** tab accepts plan IDs, requirements, RTL files, test names and physical block IDs. In an IP record, expand the five stages to inspect individual links. The SDD tracker includes a plan picker.

## Ownership and scope

Knowledge Space maintains [plans](plans.tsv) and [allocations](allocations.tsv). The existing ARD → SoC → subsystem → IP hierarchy keeps its original IDs. Each IP has one primary or proposed plan and may also have shared plans. The design subsystem in `basis` identifies the reviewed allocation behind a primary or shared link. A proposed link uses the local subsystem instead. The ID alone does not establish a design decision.

52 drafts group design work by interface and behavior. Expert, attention and vector plans split the tile subsystem. DMA recovery and package fault containment share `sys/S31`. 13 proposals cover additional NAND and UCIe scope. The plans summarize the intended architecture and open design checks. The linked requirements contain the detailed acceptance criteria and the source of each constraint. No plan has received engineering approval.

A source line indicates where reviewers looked. It can identify missing behavior in an existing module. For example, check the status on [the TSV diagnostic plan](../wiki/microarchitecture/MA-TSV-DIAG.md) before crediting any implementation. Models, unassigned work and external physical reviews stay separate. The design mapping distinguishes a directly mapped block from its enclosing block. The local physical scope can include additional related blocks. A past layout on a block does not close a new requirement.

## Review and update

1. Edit the TSV sources. Use a stable `MA-` ID, title, interface, data flow and control or budget checks. Where available, reference a design paper relative to the pinned design tree. Keep unresolved constraints explicit. Maintain one row per IP and plan pair.
2. Run `make` and `make sync-check DESIGN=../Anthropic_concept_to_gds`. Inspect changes to [the catalog](catalog.json), wiki pages and dashboard. Remove retired generated pages explicitly. Commit the reviewed sources and generated outputs together.
3. The SHA-256 plan revision covers the definition and sorted member, role and allocation records. Source history is in Git. Test outcomes and layout runs have their own provenance. A plan revision by itself never changes implementation, revalidation or acceptance decisions.
4. Concept to GDS consumes the committed data through its V8.1 refresh. It checks the reviewed IPs, allocations, RTL references, verification counts, physical links and wiki pages against its pinned database. Changes to the shared renderer require review in both repositories. Webhook dispatch depends on repository configuration. Scheduled reconciliation is also supported.

## Retrieve the engineering path

```sh
python3 tools/context.py MA-DMA --full
python3 tools/context.py sys/S31 --full
python3 tools/context.py gds:rtl/soc/chan_dma.sv
python3 tools/status.py trace MA-ATTN
python3 tools/wiki.py trace MA-READ-ECC
```

[SQLite](../db/soc.sqlite) keeps evidence scoped to each IP. Joining RTL lines directly to tests and physical targets multiplies rows. Query each set independently. Use `count(distinct requirement)` across plans.

```sql
SELECT ip, plan, role, implementation, rtl_anchors, verification,
       verification_status, passed, conditions, evidence_rows, revalidation
FROM ma_trace WHERE requirement = 'need/ecc';

SELECT path, line, url FROM ma_rtl WHERE plan='MA-READ-ECC' AND requirement='need/ecc';
SELECT condition_id, test, outcome, path FROM ma_evidence
WHERE plan='MA-READ-ECC' AND requirement='need/ecc';
SELECT physical_id, stage, historical_run, report_url FROM ma_physical
WHERE plan='MA-READ-ECC' AND requirement='need/ecc';
```

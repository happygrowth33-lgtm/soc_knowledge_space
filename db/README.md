# SoC status database

The [current timing review](../wiki/Retiming.md) uses `eng_latest_corner` for target slack, `eng_retime` for the recheck reports, `eng_aligned_liberty` for the ten libraries and `eng_candidate_delta` for six RTL comparisons. `eng_grid` exposes current power estimates and `eng_grid_history` includes prior measurements. Check `eng_attempt` for KV-004. Use the [new archive catalog](../engineering/records/archives/gds-20261231-pvt.json) for the raw evidence.

The [physical follow-up](../wiki/Closure.md) adds `eng_gds_delta` for same-input comparisons and `eng_grid` for block power, rail drops, branch current and workload warnings. Join `eng_build_scope` on build to find affected requirements. Use `eng_die` and `eng_die_macro` for the partial hierarchy and its earlier routed macros. Query `eng_attempt` for KV-003. The [second catalog](../engineering/records/archives/gds-20261231-followup.json) indexes the originals.

The [GDS extension](../wiki/GDS.md) adds `eng_gds_status` for one row per block layout, `eng_gds_trace` for requirement links, `eng_gds_corner` for first observations and `eng_gds_sweep` for separate period experiments. Use [engineering queries](engineering_queries.sql) and the [archive catalog](../engineering/records/archives/gds-20261231.json). The existing package inventory excludes these experiments.

**Schema 13 · V10.1** adds a [physical inventory](physical.sql) for the NPU and HBF, including stage reports, build inputs, memory capacity, gaps and change comparisons. See [SQL queries](physical_queries.sql) and the [counting rules](../physical/README.md). Use `ppa_die_totals` or `ppa_package_totals` for totals and `ppa_trace` for relationships.

[View the V10 ER diagrams and example queries](../architecture/database_erd.md). The [proposed integration tables](../integrations/README.md) belong to a separate private store.

**Schema 12 · V10** joins the existing microarchitecture allocations to RTL versions, configured builds, run attempts, engineering changes and physical evidence. See [engineering schema](engineering.sql), [example queries](engineering_queries.sql) and [build procedure](../wiki/Engineering.md). The SQLite file is regenerated. Keep source records in `engineering/`. `eng_release_trace` is one row per IP, while `eng_history` is one row per configured build.

Schema 11 adds [Micro Architecture Planning](../planning/README.md). Use `micro_architecture` for independent plans and `ma_allocation` for primary, shared and proposed links. `ma_trace` contains one row per plan and IP. Query `ma_rtl`, `ma_evidence` and `ma_physical` separately using both `plan` and `requirement`. Use `sdd_progress` for coverage to avoid counting shared IPs more than once.

[V8](../wiki/V8-guide.md) adds `v8_status` for one revalidation decision per IP, `v8_queue` for affected IPs, `v8_change` and `v8_impact` for Git changes, `v8_result` for run provenance and `v8_pending` for tests without current passing evidence. Review `v8_unmapped` before concluding that a change has no impact.

## Read the latest results

Use [the retest ledger](../wiki/retests.md) or query `blocker_review` for all 28 originally blocked items. It keeps `verification_status`, `retest_status`, the measured result, the remaining action and the evidence path together. The `followup` table contains the nine items with new evidence. The original snapshot stays intact.

Schema 10 adds [FPGA evidence](../wiki/FPGA.md) and fixed-layout timing samples. `fpga_status` has one row per IP. `fpga_evidence` links each physical observation to its probe, timing report, bitstream digest, board log and open conditions. Filter on `latest=1` for the most recent hardware run. Use `layout_window` for the separate timing sweep. The 900 ps constraint remains the acceptance target.

The `experiment` table includes 11 checks in the [first directory experiment](../runs/2026-12-30-directory/README.md) and 20 in the [cloud follow-up](../runs/2026-12-30-cloud/README.md). Look up `requirement_run` by requirement or experiment ID to get its platform, units, denominator, report and log. Multiple requirements can use one run. Several runs replay the same vectors. Count unique tests by stimulus and configuration. Use `architecture_trace.experiment_ids` to find the corresponding ARD, subsystem, IP and verification records.

The `physical_trial` table records 46 Google Cloud OpenROAD timing analyses. Compare `setup_tns_ps` and `area_um2` alongside worst slack. Filter on `selected=1` for the currently selected layouts at both corners. Use `report` for slack and `routing_report` for the shared detailed routing log. Check electrical violations even when routing is clean. The `architecture_trace` view adds follow-up fields and a summary of each associated layout without duplicating the 425 paths. The [independent local replay](../runs/2026-12-29-retry/README.md#physical-design) stays separate.

## SDD joins with Concept to GDS

Use `sdd_status` for a single row per IP and `sdd_progress` for hardware counts by domain. `sdd_path` preserves primary and shared design allocations. Join by the reviewed ID, never the subsystem name. `sdd_source` links to the exact RTL and evidence files. `sdd_evidence` retains the evaluated condition, test and result file digest. An empty approval field means no approval was linked.

For firmware, `sdd_symbol` covers controller addresses and ABI fields. `sdd_guide`, `sdd_instruction` and `sdd_fw` connect procedures to their IPs. The local channel map remains in `register`. Use `sdd_operation` for read, write, erase and secure erase. Review differences in `sdd_check_diff` before interpreting a historical pass. See the [crosswalk](../wiki/SDD.md) and [refresh procedure](../wiki/SDD-workflow.md).

[Download SQLite](soc.sqlite) · [Example queries](queries.sql) · [HBF guide](../wiki/HBF.md) · [Dashboard](../index.html)

## Trace a design decision

Use `architecture_status` for counts across the [10 goals](../wiki/ARD.md). It counts each IP requirement once and separates model results. Use `architecture_trace` for the 425 paths from an architecture goal through a subsystem, IP, verification and physical target. An IP may have several paths. The [CSV](../wiki/architecture.csv) exports this view.

- `architecture_goal` records the design rationale, operating conditions, acceptance criteria, firmware duties and unresolved questions.
- `subsystem_plan` contains the stimulus, pass condition and evidence to save for each of the 34 subsystems. The anchor is one example. Join on `subsystem` for the full list.
- `basis_link` maps each goal, subsystem and IP to its sources. Resolve local PDF links from the repository root. For publisher access pages, use the edition and locator in the label.
- `layout_history` links each recorded run to its original report. Compare `stage`, `historical_stage` and `physical_review` in the trace. A separate review scope has no block run. `baseline_evidence_count` counts recorded baseline evidence rows only. Later observations can appear in `verification_note`.

Use `hbf_requirements` for the 50 baseline features. Join `hbf_check.requirement` to `hbf_requirements.id` for the 326 checks in the separate RTL review. Use `hbf_inventory` for source coverage. The source rows can point to several design areas. A link indicates where to look for evidence.

English names and instructions are in `architecture_en`, `requirement_en`, `review_en`, `register_en`, `response_en`, `irq_en`, `layout_en`, `profile_en` and `ucie_topic_en`. The original review text stays in the corresponding design tables. The database contains no PDF body text.

## 한국어 안내

[SQLite 파일](soc.sqlite) · [스키마](schema.sql) · [전체 추적표](../wiki/trace/index.md) · [FW 가이드](../wiki/fw/README.md) · [홈](../README.md)

**2026-12-29 기준 스냅샷**이다. 개발 서버에 실시간으로 연결하지 않는다. 도구는 설계 검토본, 레지스터 테이블과 후속 시험 요약을 읽어 로컬에서 재생성한다. PDF 원문은 이 DB에 들어 있지 않다.

| 궁금한 점 | 테이블 또는 뷰 | 읽는 방법 |
|---|---|---|
| 영역별 진행률 | `soc_status` | 200개 조건을 분모로 쓴다. 모델에서만 검증한 1건은 따로 집계한다. |
| 아키텍처에서 P&R까지 | `trace`, `node`, `edge` | 한 조건에 물리 블록이 여러 개일 수 있다. 조건 수는 DISTINCT id로 집계한다. |
| 검증·누락·원인 | `requirement`, `open_items`, `evidence`, `source_line` | baseline은 고정 검토본, observation은 후속 관찰이다. hbf_review는 HBF 50개에만 적용되는 별도 RTL 검토다. |
| 실행 요약 | `run` | 수정 전, 시뮬레이션, 진단, 기동 횟수, 보드 시험을 scope로 구분한다. 서로 다른 단위를 더하지 않는다. |
| 변경으로 다시 볼 블록 | `pnr_review`, `pnr` | 기존 단계, 위반, 영향 범위를 함께 확인한다. separate는 개별 배선 결과가 없는 범위다. |
| FW 레지스터·필드 | `register`, `field`, `fw_status` | 바이트 오프셋, 비트, 접근 방식, 리셋, HBF 페이지와 관련 기준으로 연결한다. reset이 NULL이면 고정값 미정이다. |
| 제어기 ABI와 오류 | `hal`, `mailbox`, `enum`, `response`, `irq` | 코드와 주소 공간을 함께 지정한다. |
| 판본과 후보 관계 | `metadata`, `document`, `candidate_link` | 원본 SHA-256과 리비전, 심사 후보 ID를 확인한다. |
| 신규 요구사항 | `proposal_status`, `requirement`, `trace` | `scope='proposal'`인 62건은 `baseline`이 NULL이다. `verification_status`, `test_plan`, `stage`와 `historical_stage`를 분리한다. |
| 매체 비교 | `nand_profile`, `profile_link`, `public_ref`, `requirement_ref` | `read_us`를 조회할 때 `read_basis`를 함께 읽는다. NULL은 미확정이다. |
| UCIe 명세 | `ucie_section`, `section_link`, `ucie_trace` | `scope`는 해당 절의 적용 검토안이다. 직접 매핑이 없는 절도 LEFT JOIN으로 남긴다. |

```sh
python3 tools/status.py status
python3 tools/status.py fw 0x330
python3 tools/status.py fw ISTAT
python3 tools/status.py code 0x4
python3 tools/status.py trace hbf_rd_dir
python3 tools/status.py trace ARD-09
python3 tools/status.py section 3.8
python3 tools/status.py profile NAND-REF-04
```

## 이번 릴리스에서 우선 검토할 것

[실행 가능한 질의 모음](queries.sql)을 SQLite에서 사용한다. 다음 예시는 레지스터에서 변경 영향이 있는 P&R 기록으로 바로 연결한다.

```sql
SELECT f.reg, f.requirement, f.title, f.baseline, t.block, t.stage, t.impact
FROM fw_status AS f JOIN trace AS t ON f.requirement = t.id
WHERE f.reg = 'RDCFG' AND t.impact IS NOT NULL
ORDER BY f.requirement, t.block;
```

[FW 점검](../wiki/fw/boot.md) · [검증 기록](../wiki/lab.md) · [갱신 지침](../AGENTS.md)

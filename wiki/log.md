# 변경 이력

## 2026-12-31 · One record per build and a 32-plane hardware check

[Build history](BuildHistory.md) now combines version, reference, restart, timing, cell counts and verification in a [single export](build-history.csv). The two FPGA builds for [KV-019](RetryECO13.md) illustrate how recipe changes affect the same RTL. Only the second ran on the board. It passed all 128 retry cases and 384 arbitration cases using modeled NAND responses.

## 2026-12-31 · Directory arbitration and two routing revisions

The [one-hot directory](DirectoryECO13.md) passed selector equivalence and both retry workloads. Its worst setup path regressed, so it remains a standalone trial. [ECO18](ChannelECO18.md) added 343 read and data connections. [ECO19](ChannelECO19.md) added 205 standard-cell connections. Together the revisions replaced 94 earlier routes, preserving their endpoints.

## 2026-12-31 · Extended RTL audit and ECO15 to ECO17 channel wiring

The [43-file comparison](VersionAudit.md) covers the RTL paths referenced by the recorded manifests. It identifies the scheduler still present in the partial GDS. [Three data reruns](ParentECO12.md) measured the timing cost of extra routing iterations from the same clock tree. The [adapter hold trial](AdapterECO12.md) resolved the previous M4 router violation but still fails timing and independent DRC. [ECO15](ChannelECO15.md) and [ECO16](ChannelECO16.md) preserve pin locations while rerouting 21 earlier pairs. [ECO17](ChannelECO17.md) connects 602 more nets without removing earlier wires.

## 2026-12-31 · ECO12 hardware and physical trials, ECO13 and ECO14 channel wiring

[KV-018](RetryECO12.md) passed the 512 cases that exposed the KV-017 failure. The [standalone directory](DirectoryECO12.md) and [adapter](AdapterECO12.md) have separate timing, connectivity and physical checks. The [physical controls](ParentECO12.md) expose the reference run, the restart ODB and the exact synthesis inputs. The [ECO14 stream](ChannelECO14.md) adds 11,666 named routes per channel over ECO11. KLayout, gdstk and OpenDB agree on the wiring inventory. Each of the [ECO12](ChannelECO12.md), [ECO13](ChannelECO13.md) and ECO14 archives was restored from its private object generation and the GDS matched the local file byte for byte.

## 2026-12-31 · Host retry isolation

[One-file substitutions](RetryIsolation.md) isolate the host retry failure on the synchronized design. Four new full read runs and five simulated probe traces are linked to the exact RTL versions. The [minimal patch](../engineering/gds/eco11/host/retry.patch) passed the read suite and matched the previously recorded KV-016 words. Board and GDS acceptance are unchanged.

## 2026-12-31 · ECO11 source comparison, retry failure and physical revision

[Parent history](ParentECO11.md) adds 18 OpenROAD runs across seven linked netlists. [Synthesis](SynthesisECO11.md) checks the changed inputs against earlier physical cuts. The [local scheduler](RegressionECO11.md) passed six seeds but its timing and congestion still fail. [KV-017](RetryECO11.md) reproduced a retry defect on the synchronized plane. The [standalone adapter](AdapterECO11.md) has detailed routing and independent design rule results. The [partial GDS](ChannelECO11.md) adds 12,714 upper nets per channel and retains the previous parent blocks. The [catalog](../engineering/records/archives/gds-20261231-eco11.json) records 26 immutable object generations.

## 2026-12-31 · Separate worktree and synchronized design checks

[RTL comparison](ParentECO10.md#what-changed-in-the-synchronized-design) records 7 differences across 28 paths between the development worktree and design revision `adbdae87`. Keep KV-016 attached to the tested plane. The synchronization job now publishes the engineering dashboard with the refreshed revalidation queue. Context lookups bind repeated SQLite parameters by name across Python versions.

## 2026-12-31 · ECO10 physical trials and host retry

[Parent routing](ParentECO10.md) adds 18 OpenROAD runs, 103 saved stages and 36 timing estimates across three unchanged netlists. The [impact checker](ParentCI.md) identifies new placement work and checkpoint dependencies. The new GDS keeps the earlier parents and adds 8,717 upper nets per channel. Timing and 32,178 upper nets per channel remain open. [KV-016](RetryECO10.md) passed 512 retry cases with the original firmware restored. The [private archive inventory](../engineering/records/archives/gds-20261231-eco10.json) pins the original data to 22 object generations.

## 2026-12-31 · ECO9 parent RTL and checkpoint history

[Read experiments](ParentECO9.md) added 16 physical runs, 32 corner estimates and the versioned checker history. Two 32-plane failures now point to their passing reruns. [KV-015](evidence/eco9/board.log) passed the release and mask comparison. Setup, hold and congestion remain open. The [ECO8 partial stream](ParentECO8.md) retains the same source checkpoints.

## 2026-12-31 · Grant capture on KV260 and the three channel parents

[KV-010 and KV-011](DirectoryECO.md) checked 65,536 modeled reads in total on two directory configurations. Both passed and restored the starter firmware. The two runs repeat four existing requirement links. The three mapped parent netlists matched the names and directions of all 19,879 planned signal pins.

## 2026-12-31 · RX hardware verification and extended HBF routing

[KV-009](../runs/2026-12-31-evtbnd/README.md) passed all 512 cycles at 50 MHz and detected all eight injected sequence errors. Five requirements now have a scoped result from the latest board run. Seven more retain earlier hardware evidence. The board returned to the starter firmware.

The [routing trials](ChannelECO.md) left 77,746 units of overflow on M7 and 48,784 on M8. The M8 run relaxed special routing rules on 16 nets. Neither trial closed timing. A separate M7 run stopped after 88 iteration starts and remains outside the completed results. The partial base die still has 40,895 unwired nets per channel.

## 2026-12-31 · HBF channel pin alignment

The [revised plan](ChannelECO.md#revised-channel-pin-plan) preserves the original 5,980 connections and adds 7,133 wires to planned endpoints. Both global routing and slow-corner timing remain open. The [pin change list](../engineering/gds/eco6/mapping.csv) records the old and new coordinates. The previous layout remains searchable by its archive and GDS hash.

## 2026-12-31 · RX at 1 GHz and the HBF routing limit

[Measured results](ChannelECO.md) cover 26 new GDS files, 260 timing samples, the two KV260 builds and the partially routed HBF base die. Three receiver layouts meet both timing corners. The directory and full die remain open. The [dashboard](../engineering.html#gds) distinguishes per-build timing, estimates from global routing, and physical wire counts.

## 2026-12-31 · First channel signal metal in the HBF base die

[Channel integration](ChannelECO.md) adds 5,980 straight connections per channel with geometry checks on the serialized GDS. All 9,418 top-level signal locations and 1,152 power rails now agree with the inherited die. Full-channel routing remains congested.

## 2026-12-31 · Both queued ECOs on KV260

[KV-007 and KV-008](ChannelECO.md) link the 100 MHz bitstreams to two RTL revisions, 1,024 measured status words, four requirement IDs and restoration logs. The database keeps separate FPGA and ASIC clocks.

## 2026-12-31 · RX events, directory selection and channel interfaces

[The first ECO comparison](ChannelECO.md) records dual-simulator results for four isolated candidates and the origin of all 45,341 macro pins in the upper channel. The target clocks are unchanged.

## 2026-12-31 · P0 hardware and physical results

The [P0 report](P0.md) links two KV260 runs, 20 additional block GDS files, 200 timing observations and 40 vectorless power estimates. The [assembly map](hbf-assembly.svg) identifies the channel placements and pin chain. The physical outputs and the two tested queue settings remain separate. The board coverage still spans nine requirements.

## 2026-12-31 · HBF die assembly

[Checkpoint 2](P0.md) adds 128 channel placements, the pin chain and 21 LEF memory abstracts. Two readers checked the serialized file. Signal routing and device geometry remain open.

## 2026-12-31 · P0 RTL and pin checks

[Checkpoint 1](P0.md) records independent XSim and Verilator comparisons, a 512-bit CRC timing experiment and the interface checks for the full HBF die assembly.

## 2026-12-31 · Fast-corner recheck and direct grants

The [timing recheck](Retiming.md) preserves all 92 earlier corner measurements and identifies five new hold failures. Six additional routes bring the total to 52 block layouts. Two RX netlists each matched 32,768 cycles. [KV-004](../runs/2026-12-31-direct/README.md) verified the corrected probe with the same four requirement links. Its predecessor failed XSim. The private catalog adds 16 packages. The base die and approval decisions remain unchanged.

## 2026-12-31 · HBF hierarchy, reset hardware and physical experiments

[KV-003](../runs/2026-12-31-reset/README.md) validated the reset candidate on a physical KV260 with 512 seeds. The [follow-up](Closure.md) adds 21 routes, 42 target corners, 22 sensitivity measurements and 12 grid estimates. A partial HBF GDS includes 160 detailed placements. The independent coordinate comparison used the restored file. ECC geometry, full-die integration, target timing and geometry review remain open. The board run repeats four requirement observations and preserves the previous approval decisions.

## 2026-12-31 · Block GDS and gate replay

Added [25 GDS exports](GDS.md), 50 target-corner records, 14 STA sensitivity measurements and 29 private archive receipts. The original diagnostic shell reproduced unknown status bits. The isolated reset candidate matched the existing KV-002 vectors after routing. Geometry markers and electrical violations remain visible. The package tally, hardware run count and requirement decisions are unchanged.

## V10.1 · Package inventory and physical evidence

Added the [physical design inventory](physical/index.md) from the design revision `0b531130a9` and the associated [English dashboard](../physical.html). The database distinguishes replicated logic, hard children, memory and uncounted work. It retains the original review status and separately reports V10 build comparisons.

## 2026-12-30 · V10 architecture and integration proposal

Published the [Korean report](../reports/V10.0/README.md), [editable diagrams](../diagrams/README.md) and [enterprise integration design](Integration.md). The schema and verification decisions are unchanged. The new design describes a read-only pilot and keeps private records separate from the distributed snapshot.

## 2026-12-30 · V10 engineering history

Added [versioned builds](V10.md), draft ECO and lesson records, verification attempts and coverage, historical power estimates, approval gates and the [private archive workflow](Engineering.md). A new KV260 run and cloud gate replay returned the same 512 vectors. The 900 ps setup target remains open.

## 2026-12-30 · Micro Architecture Planning

Added [65 design plans](microarchitecture/index.md) and 322 explicit IP assignments. The four-level requirement tree and existing approval decisions are unchanged. The two dashboards use the same IP-scoped catalog. Shared plans keep their own revision and preserve each requirement’s RTL anchors, test scope and physical context.

## 2026-12-30 · Physical FPGA evidence by requirement

[The FPGA matrix](FPGA.md) distinguishes four latest results, five earlier results and 253 IPs with no recorded KV260 check. The [32-vCPU run](cloud.md) added 20 checks, 24 OpenROAD corner reports and physical results for 32,768 reads. The current selection clears hold, electrical and routing checks. Setup remains open. See the [run report](../runs/2026-12-30-cloud/README.md) for the RTL patch, comparison with the prior design and reproduction steps.

## 2026-12-30 · V8.1 requirement sync

Added [source versions, mapping and database comparison](V8.1.md) to the English dashboards and context API. The starting projections agree on 200 shared IPs. The 62 proposals have explicit references and retain their proposal status. GitHub Actions supports a peer dispatch on push and scheduled reconciliation. Cross-repository delivery requires the sending repository’s Actions secret.

## 2026-12-30 · Cancellation and fill tests

[Three RTL variants](cloud.md) passed the same XSim workload on Google Cloud. Fault injection detected both targeted errors. Physical implementation is tracked separately.

## 2026-12-30 · English SDD dashboard

The [V8 tracker](../sdd.html) and [retest queue](V8.md) use English labels. The tracker reads titles and expectations from the English requirement table. [Display translations](../tools/en/sdd.tsv) follow the exact reviewed text for criteria, checks, actions and firmware side effects. A changed source phrase requires an updated entry. The published IDs and decisions still come from the database.

## 2026-12-30 · V8 measurement links

The [V8 scanner](V8-guide.md) now reads each experiment's requirement list and checks its log against the run manifest. It links 11 measurements to 13 requirements through 42 references. The board, simulator and routed results share input vectors. Their entries retain the design mismatch for the patched directory and plane. The [revalidation queue](V8.md) reflects the committed evidence.

## 2026-12-30 · FPGA and OpenROAD results

The [completed directory experiment](../runs/2026-12-30-directory/README.md) adds the physical board check, four read regression seeds, a reset testbench fix, three detailed routes, six corner analyses and three functional netlist replays. The board matched 64 simulated status words and returned to the original image. ASIC setup and slew remain open. The [database](../db/README.md) now links measurements to requirements through schema 9. Both dashboards and the context command use these links. The original review is unchanged.

## 2026-12-30 · V8 재검증 판정

- [Git 변경 및 시험 연결](V8.md)을 추가했다. 커밋된 두 트리의 변경과 실험 결과를 대조한다. V8은 기존 검증 및 승인 판정을 보존한다.
- [디렉터리 비교 실험](../runs/2026-12-30-directory/README.md)의 XSim·Verilator 로그와 경로 시험을 `nand/N30`에 연결했다. 설계 기준선과 해시가 다른 실험은 재검증 대상으로 유지한다.

## 2026-12-30 · Read directory simulation

The [one-hot selector experiment](../runs/2026-12-30-directory/README.md) passed the 128-plane read-path suite and nine page-move tests. Google Cloud XSim and Verilator agreed on 4,096 completions. This checkpoint covers simulation. The report tracks the independent FPGA and physical design steps.

## 2026-12-29 · Host retry, link startup and OpenROAD

Added the [RTL patch and run report](../runs/2026-12-29-retry/README.md), direct links to the recorded tests and a [28-item retest ledger](retests.md). The marked cases cover data integrity, link startup, reset and read status. The read plane met timing in two ASAP7 corners. The parent directory still misses setup. The original decisions remain unchanged. Schema 6 and the Retests tab expose the new results.

## 2026-12-29 · SDD 연결과 HBF 관찰 차이

- [설계 검토본 92dd1d85](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping)과 기존 검토본의 IP 200건, 소스 336곳, 실행 근거 658건 및 배치 기록을 대조했다. [통합 표](SDD.md)는 기존 제안 62건을 별도 표시한다.
- HBF 공개 PDF와 추출문 해시, 기능 50개와 세부 점검 326개의 구성 및 문장을 확인했다. 설계의 그래프와 위키의 실험 기록은 기능 9개와 세부 점검 76개의 상태가 다르다. [차이 목록](SDD.md#hbf-review-differences)에 두 값을 보존했다. 실험 판본, 검증 판정과 승인 기록은 변경하지 않았다.

## 2026-12-29 · Architecture reviews

- The [architecture index](ARD.md) covers 10 goals and 34 subsystems. Each subsystem records a setup, pass criterion, evidence list and source references for the allocated IP checks.
- [The trace CSV](architecture.csv), dashboard and SQLite export cover 262 IP requirements and 425 paths to physical targets. Counts by goal use distinct IP requirements. The historical layout records and baseline verdicts are unchanged.
- The LLM context now returns architecture decisions, subsystem tests, original citations and layout report links with each query.

## 2026-12-29 · HBF review and English dashboard

- [HBF guide](HBF.md) separates the 50 baseline requirements, 326 checks in the RTL review and 1,139 source entries. Thirteen entries still need a link or a decision to exclude them.
- [The English dashboard](../index.html) keeps the original identifiers and lets readers trace a design goal to registers, checks and physical blocks. The [firmware walkthrough](guide.md) flags the difference between the ST_DEAD definition and the later read test.
- The bandwidth target uses decimal units from HBF Table 2. Page 15 uses TiB/s. No baseline result or hardware qualification changed.

## 2026-12-29 · 첫 번째 설계 검토본

- [원자료](../raw/README.md)에서 HBF, UCIe, AoU, ONFI와 공개 NAND 부품 자료의 판본과 쪽수를 고정했다.
- [ARD 초안](ARD.md)에서 6개 설계 목표와 21개 서브시스템을 제안했다. 이전 검토의 200개 조건과 53개 레이아웃을 연결했다.
- [AoU Appendix D](profile.md)의 위치와 프로파일 ID를 확인했다. Error 메시지 인코딩은 열린 질문으로 남겼다.
- [재시도](retry.md), [플릿 유실](link.md), [FPGA 시험](lab.md)을 고정 검토본과 분리했다. 변경된 하위 회로가 기존 P&R에 미치는 영향도 표시했다.

- [FW 가이드](fw/README.md)와 [상태 DB](../db/README.md)에 채널 레지스터, 컨트롤러 메일박스, IRQ 원인, 응답 공간과 검증 근거를 통합했다.
- [현황판](../index.html)에서 ARD, 레지스터, 응답 코드, IRQ 원인과 물리 블록을 검색해 서로 연결된 검증 결과를 확인할 수 있다.

[홈](../README.md) · [편집 지침](../AGENTS.md)

## 2026-12-29 · 고성능 NAND와 UCIe 3.0

- [ARD-07~10](ARD.md)에서 [신규 요구 62건](trace/proposals.md)을 별도로 배정했다. 배선 이력은 기존 블록에 보존하고 새 시험과 분리했다.
- [장치 5종](trace/profiles.md)의 미정값·평균값·설계 가정을 구분했다. 3 µs와 128개 플레인의 이론 한계가 SG3에 미달하는 이유를 [계산](bandwidth.md)에 남겼다.
- [UCIe 색인](trace/UCIe.md)에서 절 번호별 검토와 설계 조건을 연결했다. 원문과 앞뒤 문맥은 로컬 전용 검색기로 분리했다.
- [현황판](../index.html)과 [DB](../db/README.md)에 신규 조건, 원문 절 위치, FW 링크와 역방향 추적을 추가했다.

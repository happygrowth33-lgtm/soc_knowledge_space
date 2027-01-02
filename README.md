# SoC Knowledge Space

## NPU and HBF integration · 2 January 2027

The compute top now performs projection, rotary position embedding,
attention, softmax, KV caching and expert selection. It sends packed
activations and selected experts directly to the existing engine. Firmware supplies weights, rotation coefficients,
router scores and gates. **Full-chip GDS remains blocked.**

| Test | Result and scope |
|---|---|
| KV260 at 50 MHz | Both front-end replays passed, covering 64,293 and 387,433 records including resets and expected rejections. The original starter image was restored after each test. |
| Captured attention | One selected query and head from each of 43 layers. All 22,016 quantized output values and 258 expert IDs matched their fixed-point references. Mean output cosine against floating point was 0.999589 with a substitute zero sink logit. |
| Synthetic network | The integrated expert engine simulated 43 dependent layers with two channels, 512-wide queries, six of eight candidates and memory models. All 11,008 sums matched. A repeat produced identical output in 1,978,474 cycles. |
| Two-die simulation | Three layers with 512-wide queries passed twice from cold boot and once with link and flash faults. Each run checked 61,440 lane words and 768 sums. The PHY and external memories were modeled. |
| HBF path across all 43 layers | Eight separately booted segments matched the continuous synthetic run at every layer. All 880,640 lane words and 11,008 sums passed. Seven boundaries used recorded state. |
| Other models | All 36 synthetic configurations across 35 profiles passed attention checks. 28 sent all choices, seven checked ranking only and one was dense. Four MiniMax profiles exercised native Top-4 or Top-8. |
| Default 16-channel configuration | Structural checks completed without errors. Product mapping and routing remain open. |
| Exploratory layout | Four standalone logic blocks reached GDS. The combined front end has a partial stream with 19 missing SRAM layouts. Setup and hold were positive at both corners on a repaired trial. Well-tap distance violations fell to zero. The independent geometry check still found 27,778 markers and electrical violations remain. |

The board image covers the front end. The engine and base die were
tested in simulation. This revision has no checkpoint text-generation
benchmark or fabrication approval. The earlier decoder comparison below
uses the previous design.

## DeepSeek V4 Flash · 43-layer comparison · 2 January 2027

The decoder used simulated attention products, KV cache reads and expert
IDs in all 43 layers. The combined run also used the existing FP4 expert
engine. The host computed projections, compression, softmax, routing scores,
shared experts, residuals and output tokens. The first three layers used
the checkpoint's ordered routing table.

| Same three short prompts | First batch output | Total time | Exact answers |
|---|---|---|---|
| CPU control | 183.39 s | 264.61 s | 2 of 3 |
| Attention, KV and routing RTL with CPU experts | 312.38 s | 417.32 s | 2 of 3 |
| Three blocks and routed FP4 expert RTL | 1,970.33 s | 2,806.68 s | 2 of 3 |

All eight emitted IDs including stop tokens matched across the three paths.
Every path missed the same bit question. This measures agreement on three
prompts. The host times include simulation and reference checks and give
no device throughput estimate.

| Verification | Measured coverage |
|---|---|
| Combined run | 172 layer visits. All checked integer attention and expert results matched their arithmetic references. |
| Numerical comparison | Relative attention output error was 4.36%. Median matched expert output error was 1.23%. The combined run shared 93.02% of selected expert IDs with the CPU. |
| HBF | A separate read-controller and error-correction replay with modeled NAND matched 258 expert results. Delayed delivery also matched. |
| KV260 | One prefill position per layer. One attention head and all six selected IDs matched. The separate FP4 image reproduced 12,384 sampled accumulators. Starter firmware was restored. |
| Other models | Synthetic tests exercised 36 attention configurations from 35 profiles, including MiniMax. Only DeepSeek used a complete checkpoint. |

These observations add no product acceptance or ASIC layout credit.
The board ran sampled replays. The full decoder ran on the host with RTL
simulation. Detailed records and the current database remain private.

## Earlier expert-only experiment · 2 January 2027

A host decoder used the NPU's simulated routed expert path in all **43 layers**. Attention, routing, shared experts and token selection ran in software. The flash and HBM interfaces used behavioral models.

| Check | Result |
|---|---|
| RTL arithmetic | 160,628,736 accumulators matched the integer reference. |
| Base die | A separate replay connected the read controller and error correction RTL to modeled NAND. All 258 expert samples matched. |
| Late input | All 258 sampled experts reproduced the same results after staging through modeled HBM. |
| KV260 | 12,384 sampled results matched across all 43 layers. The FPGA exercised a PE row on a single prefill position. |
| Short regression | The RTL-assisted run matched 3/3 CPU token sequences and answered 2/3 questions correctly. |
| Elapsed time | The RTL-assisted batch took 2838.8 s and the cloud CPU control took 398.7 s. Simulation and checking time do not predict silicon speed. |

These observations relate to ARD-03 and ARD-04. Existing acceptance decisions, ASIC timing and layout status remain unchanged. Detailed traces and the current database remain private.

## Project status through ECO34

**The integrated HBF layout remains partial.** The latest assembly experiment connected more channel signals. The selected layout still uses the earlier parent blocks. Full-chip timing, connectivity and physical signoff remain open.

| Area | What changed | What remains open |
|---|---|---|
| RTL and P&R | The transmitter experiment used revised RTL. Directory and power-grid studies reused existing logic. | Resolve setup and hold failures before integration. |
| Layout | Local routing repairs reduced some violations. Clock transitions still exceed their limits. | Complete upper wiring and repeat independent rule and connectivity checks. |
| FPGA | A KV260 diagnostic passed the scheduled transfer cases under backpressure. The board resumed its previous configuration. | The diagnostic covers a modeled interface. Device qualification remains open. |
| Traceability | The review distinguishes source changes, physical reruns and assembly experiments. | A change to the selected layout requires a separate integration review. |

The current database, detailed results and build artifacts are private. Links below refer to an earlier public snapshot.

## Earlier public snapshot

**[All builds by RTL version](wiki/build-history.csv) · [How to read the results](wiki/BuildHistory.md) · [KV-019 board evidence](wiki/RetryECO13.md)**

Filter the build history by requirement, RTL label or build ID to see the control, restart checkpoint, P&R stage and recorded checks. The two FPGA builds for the 32-plane directory share the same RTL. The first had three DSP warnings. The second passed all 512 hardware cases with modeled NAND responses.

**[Why P&R ran again](wiki/VersionAudit.md) · [Directory RTL experiment](wiki/DirectoryECO13.md) · [ECO19 partial GDS](wiki/ChannelECO19.md)**

The one-hot directory changed the linked netlist and required a new floorplan, placement, clock tree and route. It passed the tested retry workloads but lost 99.037 ps of worst-case SS setup margin. The parent experiments used existing netlists. [ECO18](wiki/ChannelECO18.md) and ECO19 added 548 connections per channel without changing RTL. The partial layout now has wires on 49,079 of 54,008 upper nets per channel. **4,929 remain open.**

**[Which RTL is in the die?](wiki/VersionAudit.md)** · [Version comparison](engineering.html#rtl/eco8-data) · [100 parent runs](wiki/parent-runs.csv) · [ECO17 partial GDS](wiki/ChannelECO17.md)

The 43-file audit found a scheduler mismatch in the selected data parent. The matching local scheduler has a separate netlist and physical history. ECO15 and ECO16 moved 21 existing routes to make room for 1,719 new connections per channel. ECO17 added 602 more. The layout has wires on 48,531 of 54,008 upper signal nets per channel, leaving 5,477 open.

**[ECO12 · Which RTL changed?](wiki/ParentECO12.md)** · [P&R history](wiki/parent-runs.csv) · [KV-018](wiki/RetryECO12.md) · [Directory](wiki/DirectoryECO12.md) · [Adapter](wiki/AdapterECO12.md) · [ECO14 partial GDS](wiki/ChannelECO14.md)

The host retry patch corrected all 192 observed FPGA failures. The new directory passed 128 directed gate-level tests but still misses timing. Twelve read and data trials and two adapter layouts reused existing RTL. The die contains the previous parent layouts. Per channel, 46,210 of 54,008 upper signal nets have wires. Timing, routing and signoff remain open.

**[ECO11 · Host retry fix](wiki/RetryIsolation.md)** · [Minimal RTL patch](engineering/gds/eco11/host/retry.patch) · [Five simulation variants](engineering.html#rtl/eco11-isolate-host)

Changing only the host retry logic cleared the read failure and matched all 512 KV-016 words in simulation. KV-017 remains a hardware failure on the synchronized source.

**[ECO11 · Why we reran P&R](wiki/ParentECO11.md)** · [82 parent runs](wiki/parent-runs.csv) · [Synthesis](wiki/SynthesisECO11.md) · [Regression tests](wiki/RegressionECO11.md) · [KV-017](wiki/RetryECO11.md) · [Adapter](wiki/AdapterECO11.md) · [Partial GDS](wiki/ChannelECO11.md)

Nine of 18 new P&R runs used changed RTL. The local write scheduler passed 276 checks across six seeds. The synchronized read plane failed 192 of 512 retry cases on KV260. Timing remains open on all 18 builds. The partial die keeps the previous parent blocks and now has 34,544 of 54,008 upper nets wired per channel.

**[ECO10 · What changed in P&R](wiki/ParentECO10.md)** · [64 parent runs](wiki/parent-runs.csv) · [Rebuild decisions](wiki/ParentCI.md) · [KV-016](wiki/RetryECO10.md) · [Partial GDS](engineering.html#archive/gds-eco10-assembly)

Eighteen runs reused three existing netlists. Seventeen started fresh placements and one resumed from a clock tree. All still miss timing and routing targets. The partial GDS adds 8,717 upper nets per channel to the earlier layout. Each channel has 32,178 open upper nets.

**[ECO9 · Why P&R ran again](wiki/ParentECO9.md)** · [Reset](engineering.html#rtl/eco9-reset) · [Segmented mask](engineering.html#rtl/eco9-lanes) · [Parent history](wiki/parent-runs.csv) · [KV-015](engineering.html#build/kv260-region)

Two read RTL changes, two unchanged controls and twelve physical restarts are tracked separately. All five final simulation configurations passed. Timing and congestion keep both experiments out of the partial GDS.

**[ECO8 · RTL versions and P&R history](wiki/ParentECO8.md)** · [Compare read](engineering.html#rtl/eco8-read) · [Compare data](engineering.html#rtl/eco8-data) · [ECO8 history](wiki/ParentECO8.md) · [KV-014](engineering.html#build/kv260-banks) · [Restore the partial GDS](engineering.html#archive/gds-eco8-assembly)

The new data path improves under matched conditions. Read timing and congestion regress. The 16-channel HBF candidate reuses the routed ECO7 adapter. Timing and routing remain open.

**[ECO7 · 16-channel partial GDS](wiki/IntegrationECO7.md)** · [Parent timing and power](engineering.html#gds) · [Restore the layout](engineering.html#archive/gds-eco7-assembly)

The adapter has detailed wires. The read core and data block have placed cells and clock trees. Each channel still has 40,895 upper nets to route. The new directory fits all 64 positions and misses the 900 ps target.

**[Directory ECO and hard macro integration](wiki/DirectoryECO.md)** · [KV-010](runs/2026-12-31-capq/README.md) · [KV-011](runs/2026-12-31-pick0/README.md) · [KV-012](runs/2026-12-31-sliceq/README.md) · [KV-013](runs/2026-12-31-slice0/README.md) · [FPGA coverage](wiki/FPGA.md)

**[RX closure and HBF routing](wiki/ChannelECO.md)** · [Interactive results](engineering.html#gds) · [104 block layouts](wiki/gds.csv) · [Earlier P0 work](wiki/P0.md) · [Private channel archive](engineering/records/archives/gds-20261231-eco6.json)

Three RX layouts met the 1,000 ps target at SS and FF. The queued HBF directory still misses its 900 ps target. [KV-007](runs/2026-12-31-duoq/README.md) and [KV-008](runs/2026-12-31-tagq/README.md) each passed 32,768 modeled reads on a KV260 at 100 MHz. [KV-009](runs/2026-12-31-evtbnd/README.md) checked 512 RX cycles and detected eight injected errors at 50 MHz. The [HBF base die](wiki/ChannelECO.md#revised-channel-pin-plan) has 13,113 of 54,008 upper signal nets drawn per channel. Of these, 11,234 reach a planned macro pin. Physical signoff remains open.

**[V10.1 · Physical design and PPA](wiki/physical/index.md)** · [NPU](wiki/physical/compute.md) · [HBF](wiki/physical/base.md) · [English dashboard](physical.html) · [SQL queries](db/physical_queries.sql)

The block inventory projects **686,868,742 standard cells per compute die** and **28,031,056 per HBF base die**. Two compute dies and four base dies account for **1,485,861,708** cells. See the [counting rules](physical/README.md) for excluded logic, macros and source revisions.

**[Architecture](architecture/README.md)** · [한국어 PDF · V10.0](reports/V10.0/SoC_Knowledge_Space_V10.pdf) · [통합 설계안](wiki/Integration.md) · [Mermaid sources](diagrams/README.md)

Follow a requirement through the [current database](architecture/database_erd.md) or explore the [proposed integrations](architecture/integration_architecture.md). The report covers the V10 snapshot on pages 1–5 and the integration proposal on pages 6–9.

<details>
<summary>Preview the proposed tool integration diagram</summary>

<!-- diagram: integration -->
```mermaid
flowchart TD
    A[Email / Cude] --> K
    B[Confluence] --> K
    C[Blanket] --> K
    D[Jira] --> K
    E[Perforce / GitLab] --> K
    F[Jenkins] --> K

    K[SoC Knowledge Space]
    K --> DB[(Engineering DB)]
    K --> L[LLM Wiki]
    K --> G[Google Cloud Storage]
    K --> H[Development Dashboard]
    K --> I[AI Agent]

    I --> J[Simulation / FPGA / P&R]
    J --> DB
```
<!-- /diagram -->

[Edit the Mermaid source](diagrams/integration.mmd) · [Review the data flow](architecture/data_flow.md) · [Inspect the proposed private tables](integrations/README.md)

</details>

**[V10 · RTL versions and engineering](engineering.html)** · [Run history](wiki/V10.md) · [Trace and restore guide](wiki/Engineering.md) · [SQL](db/engineering_queries.sql)

Compare RTL manifests, investigate a failed test and open the implementation behind a timing result. The engineering view separates design changes, physical layouts, board results, estimates and approval decisions. Open the downloaded HTML locally for interactive views.

**[Micro Architecture Planning](wiki/microarchitecture/index.md)** · [English dashboard](index.html#ma/MA-READ-ECC) · [SDD tracker](sdd.html#need/ecc) · [Plan allocations](wiki/microarchitecture/trace.csv)

Follow an IP requirement through its design plan, RTL, verification and PnR. Browse 52 draft plans for the 200 reviewed requirements and 13 proposed plans for 62 additional requirements. Open [DMA recovery](wiki/microarchitecture/MA-DMA.md) to see how one IP participates in several plans.

**[FPGA verification by requirement](wiki/FPGA.md)** · [Interactive dashboard](index.html#fpga/need/retry) · [Google Cloud results](wiki/cloud.md) · [Physical KV260 log](runs/2026-12-31-tagq/fpga/board.log)

Four requirements have evidence from the latest KV260 run. Eight more have evidence only from earlier probes. The other 250 have no recorded board test. Open a requirement to see the tested behavior, remaining work, board log and Vivado timing report.

The [earlier direct probe](runs/2026-12-31-direct/README.md) matched 512 seeds across Verilator, XSim, gate simulation and the physical board. Its 100 MHz diagnostic passed. ASIC setup slack worsened from −172.827 to −425.404 ps at 900 ps versus the [reset probe](runs/2026-12-31-reset/README.md). The [earlier stress run](runs/2026-12-30-cloud/README.md) covers the twelve directory layouts.

**[V8.1 · Sync Status](wiki/V8.1.md)** · [English dashboard](sdd.html#sys/S31) · [Version and mapping ledger](sync/state.json)

**[V8 · Retest queue](wiki/V8.md)** · [V8 dashboard (English)](sdd.html#nand/N30) · [Result collection rules (Korean)](wiki/V8-guide.md) · [CSV](wiki/v8.csv)

Use the V8 filters to inspect changed requirements, see which design and test inputs differ and open the recorded results. The original acceptance decisions remain visible. Run `make v8` with both repositories checked out side by side to refresh the database and dashboards from committed Git inputs.

**[Earlier 64-seed directory experiment](runs/2026-12-30-directory/README.md)** · [RTL change](runs/2026-12-30-directory/directory.patch) · [KV260 results](runs/2026-12-30-directory/fpga/board.log) · [OpenROAD comparison](runs/2026-12-30-directory/README.md#physical-design)

Google Cloud XSim, Verilator, a physical KV260 and three routed netlists matched all 64 status words for 4,096 directory transfers. The 128-plane RTL regression passed 120 of 120 tests. At 900 ps the earlier OpenROAD layout passes hold and routing checks but misses setup by 712.413 ps at SS and 189.682 ps at FF. [Trace the results to the retry requirement](wiki/trace/IP-hbf-retry.md).

**[Retests of the 28 blocked requirements](wiki/retests.md)** · [RTL changes and run report](runs/2026-12-29-retry/README.md) · [Filter by outcome](index.html#retest/nand/N30)

The host retry fix returned all 64 replacement beats correctly. Five directed scenarios passed, four requirements have partial evidence and 19 still need new evidence. The KV260 diagnostic passed. In Google Cloud, the read plane met 900 ps in two ASAP7 corners. The read directory still misses setup. The original review remains available alongside these tests.

**[SDD dashboard (English)](sdd.html)** · [SDD · Concept to GDS](wiki/SDD.md) · [Trace a DMA transfer](index.html#sdd/sys/S31) · [Download the crosswalk](wiki/sdd.csv) · [운영 가이드](wiki/SDD-workflow.md)

Download [sdd.html](sdd.html) and open it locally for the English requirement tracker. With both repositories checked out side by side, open `sdd.html?paired=1#sys/S31` to compare the same IP in both dashboards.

Search **SDD trace** for `DMA_DONE`, `W15` or `finding/own.2`. Compare the two allocation paths, source locations and test records for the same IP. Hardware totals count each reviewed IP once. The [HBF comparison](wiki/SDD.md#hbf-review-differences) flags the different lab and graph observations for review.

**[10 architecture goals and 34 subsystem reviews](wiki/ARD.md)** · [Full trace CSV](wiki/architecture.csv) · [Architecture dashboard](index.html#arch/ARD-01)

Follow [read integrity](wiki/trace/ARD-03.md) from the [SoC requirement](wiki/trace/SOC-03.md) to the [ECC test](wiki/trace/SS-ECC.md), [IP requirement](wiki/trace/IP-nand-N30.md), [retry comparison](wiki/trace/V-nand-N30.md) and [read directory layout](wiki/trace/PNR-hbf_rd_dir.md). Each review links to the specification or design decision behind the test.

The 262 IP requirements lead to 425 paths because one test can involve several physical targets. Progress counts each IP once. A historical block result applies to its recorded configuration. New integration tests still need their own evidence.

**[LLM wiki](wiki/LLM.md)** · [Knowledge graph](wiki/trace/graph.json) · [Requirement paths](wiki/trace/trace.csv)

**[Open the dashboard](index.html) · [HBF requirements](wiki/HBF.md) · [Firmware walkthrough](wiki/guide.md) · [Download the database](db/soc.sqlite)**

Start with a question about the chip. [Can one HBF stack deliver 3.072 TB/s?](index.html#req/need/rate) [Which page should firmware read after a retry?](index.html#req/nand/N30) Each entry explains the expected behavior, what the team tested and what remains open.

The dashboard starts with **50 HBF requirements**. Eight passed the baseline review, 30 need more evidence, five are blocked and seven are deferred. Choose **All areas** for all 200 baseline requirements. **Proposals** covers 62 additional NAND and UCIe requirements.

| What do you need? | Where to look |
| --- | --- |
| A design decision and its verification history | [All architecture reviews](wiki/ARD.md) · [Worked examples](wiki/guide.md) |
| Test conditions and source pages | [50 HBF requirements](wiki/hbf-requirements.csv) · [326 checks](wiki/hbf-checks.csv) · [1,139 source entries](wiki/hbf-sources.csv) |
| A register or error code | [RDCFG](index.html#fw/RDCFG) · [Read error 0x4](index.html#fault/ST_UECC) · [Register header](include/hbf_regs.h) |
| A UCIe section and the proposed tests | [UCIe 3.0 section index](index.html#spec/§3.7) |
| Data for an engineering review | [SQL examples](db/queries.sql) · [Document versions](data/sources.json) |

Open `index.html` in a browser after downloading the repository. It works offline. The dashboard and guides are in English. The original Korean engineering notes and their IDs remain available below. The [original OCP HBF 0.7.0 PDF](raw/hbf.pdf) is included. See the [source catalog](raw/README.md) for the other specifications. Full-text extracts and search indexes stay local.

## 한국어 설계 자료

**HBF 기반 NPU 설계에서 어떤 요구가 어느 회로와 시험으로 이어지는지 추적하는 LLM 위키입니다.**

**[오프라인 현황판](index.html) · [FW 개발자 가이드](wiki/fw/README.md) · [SoC 개발 현황](db/README.md) · [SQLite 다운로드](db/soc.sqlite)**

기동 또는 장애 분석은 [부팅·복구 절차](wiki/fw/boot.md), [57개 레지스터와 124개 필드](wiki/fw/registers.md), [오류와 IRQ](wiki/fw/faults.md), [메일박스 ABI](wiki/fw/hal.md)에서 시작한다. [C 상수 헤더](include/hbf_regs.h)는 설계 테이블에서 생성한다.

[아키텍처 요구사항](wiki/ARD.md) · [전체 추적표](wiki/trace/index.md) · [P&R 53개 기록](wiki/trace/pnr.md) · [시험 기록](wiki/lab.md) · [원문 출처](raw/README.md) · [변경 이력](wiki/log.md)

## 고성능 NAND와 UCIe 3.0

[NAND 5개 후보](wiki/trace/profiles.md) · [UCIe 원문 검색 안내](wiki/ucie.md) · [11개 장과 부록 A·B 색인](wiki/trace/UCIe.md) · [신규 62건](wiki/trace/proposals.md)

ARD-07~10에서 13개 서브시스템을 거쳐 NAND 21건과 UCIe 41건을 추가했다. 33건은 시험 예정, 20건은 차단, 9건은 기능 선택에 따라 시험한다. 아래 고정 검토본과 별도로 관리한다.

- 현황판에서 **신규 조건**을 열고 `NAND-REF-04`를 찾으면 평균 읽기 3 µs의 근거와 SG3 검토 항목을 볼 수 있다.
- **UCIe 3.0**에서 `3.7`을 검색하고 `UCIE-CRC`를 선택하면 원문 p.92부터 시험 계획과 이전 레이아웃까지 추적할 수 있다. 508개 절 전체를 색인했다. 직접 연결이 없는 절도 검토 대상에 남는다.

### 한 페이지가 이동하는 동안 읽기를 재시도하면 어떻게 될까?

[ARD-03 데이터 무결성](wiki/trace/ARD-03.md) → [SOC-03 NAND 복구](wiki/trace/SOC-03.md) → [SS-ECC 재시도](wiki/trace/SS-ECC.md) → [IP-nand-N30 데이터 일관성](wiki/trace/IP-nand-N30.md) → [검증과 실패 재현](wiki/trace/V-nand-N30.md) → [hbf_rd_dir 배치·배선](wiki/trace/PNR-hbf_rd_dir.md)

이전 설계에서 페이지의 물리 위치가 바뀌면 읽기 전압 단계가 맞지 않아 정상 페이지가 유실로 보고될 수 있었다. [재시도 설계 노트](wiki/retry.md)에서 파형을 해석하는 기준과 관련된 쓰기 경로까지 확인할 수 있다. P&R 페이지에서는 같은 블록에 의존하는 다른 요구사항으로 거꾸로 이동할 수 있다.

저장소를 내려받은 뒤 `index.html`을 브라우저에서 연다. 요구사항을 클릭하면 연결된 FW 레지스터와 배치·배선 블록을 확인할 수 있다. FW 탭에서 `0x330`을 검색하면 판독 재시도 설정과 관련 판정으로 바로 이동한다.

현황판의 **응답·IRQ**에서 `0x4`를 검색하면 읽기 `ST_UECC`, 쓰기 `C_LIMIT`, 사이드밴드 `SC_CA`의 대응 방법을 비교할 수 있다. IRQ는 원인 이름이나 `0x0200`과 같은 16비트 마스크로 검색한다.

## 어디에서 시작할까?

| 설계 질문 | 첫 문서 | 확인할 증거 |
|---|---|---|
| 3.072 TB/s를 언제 달성하는가? | [채널 수와 병렬성](wiki/bandwidth.md) | [동시 측정 조건](wiki/trace/V-hbf-rate.md) |
| CRC가 맞으면 유실도 검출하는가? | [UCIe Format 6](wiki/link.md) | [재전송 시험](wiki/trace/V-ucie-999_2.md) |
| 상대 칩과 바로 연결되는가? | [AoU HBF Profile](wiki/profile.md) | [Sync 메시지](wiki/trace/IP-ucie-3366.1.md) |
| 공개 NAND로 코어를 대체할 수 있는가? | [페이지·여유 영역 비교](wiki/nand.md) | [기하 구조 조건](wiki/trace/IP-nand-N19.md) |
| 모델 결과와 실리콘 측정을 어떻게 나누는가? | [판정과 갱신 방법](wiki/method.md) | [NPU 모델 범위](wiki/trace/V-npu-R8.md) |

## 기준선

[설계 검토본](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping)은 6개 분야의 조건 200건을 평가했다. 통과 50건 중 1건은 모델 평가다. 근거 부족 135건, 차단 8건, 보류 7건이며 승인 기록은 0건이다. **검증 통과, 물리 단계 통과, 제품 승인은 별도 판정이다.** 이후 시험은 관찰 기록으로 연결했다.

| 분야 | 조건 | 통과 | 진입점 |
|---|---:|---:|---|
| HBF | 50 | 8 | [채널과 자원](wiki/trace/SS-IO.md) |
| NAND | 44 | 25 | [코어 모델과 장치](wiki/trace/SS-MEDIA.md) |
| UCIe | 17 | 8 | [어댑터와 PHY](wiki/trace/SS-ADAPTER.md) |
| NPU | 23 | 1 (모델) | [전문가·어텐션](wiki/trace/SS-EXEC.md) |
| TSV | 28 | 3 | [수직 연결과 진단](wiki/trace/SS-TSV.md) |
| 시스템 | 38 | 5 | [전원·리셋](wiki/trace/SS-POWER.md) |

## LLM과 도구에서 사용하기

Python 3.11 이상에서 아래 명령을 저장소 루트에서 실행한다. 위키 생성과 추적에는 외부 패키지가 필요 없다.
설계 자료를 바꾼 뒤 `make`로 문서와 DB, 현황판을 다시 만들고 검사한다. 기존 배포본의 검사는 `make check`로 실행한다.

```sh
python3 tools/wiki.py trace nand/N30
python3 tools/wiki.py trace PNR-hbf_rd_dir
python3 tools/wiki.py check
python3 tools/status.py status
python3 tools/status.py fw 0x330
python3 tools/status.py profile NAND-REF-05
python3 tools/status.py section 3.8
python3 tools/wiki.py trace UCIE-CRC
```

[그래프 JSON](wiki/trace/graph.json)에는 방향이 있는 관계가, [CSV](wiki/trace/trace.csv)에는 물리 대상까지 이어지는 경로가 들어 있다. [검증 자료](data/design.json)는 시험 명령, 조건, 판정과 원문 후보 ID까지 보존한다. [로컬 검색](raw/README.md)은 사용자가 보유한 원본과 위키를 함께 색인한다. 새 근거를 추가할 때는 [편집 지침](AGENTS.md)을 따른다.

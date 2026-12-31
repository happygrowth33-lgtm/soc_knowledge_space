# Overlap reads across independent planes

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`V-NAND-BW-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Stall one logical unit. Check that another unit can make progress while shared buses, buffers and busy planes have only one owner.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [IP-NAND-BW-02](IP-NAND-BW-02.md) → V-NAND-BW-02

## Source and evidence

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Integration test · [NAND bandwidth](SS-SUPPLY.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-SLICE0](../../runs/2026-12-31-slice0/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-SLICEQ](../../runs/2026-12-31-sliceq/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-PICK0](../../runs/2026-12-31-pick0/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-CAPQ](../../runs/2026-12-31-capq/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-TAGQ](../../runs/2026-12-31-tagq/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-DUOQ](../../runs/2026-12-31-duoq/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-TILEQ](../../runs/2026-12-31-tileq/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-TILE](../../runs/2026-12-31-tile/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-DIRECT](../../runs/2026-12-31-direct/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-RESET](../../runs/2026-12-31-reset/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-STRESS](../../runs/2026-12-30-cloud/fpga/board.log) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [K26-GRANT](../../runs/2026-12-30-directory/fpga/board.log) | Component | Exercised 32 independent planes, queue drain and bypass for 64 seeds. | Test physical NAND units and bus ownership under a controlled long stall. |

[Compare FPGA runs](../FPGA.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · KV260 revB | On hardware, compare all 512 result words and completion cycles for cancellation, first-fill failure and retry. Flash responses are synthetic. | 32,768/32,768 reads |
| [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · GCP Vivado | Implement the combined probe at 100 MHz and verify timing, connectivity and DRC. | 10,918/10,918 routable nets |
| [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · GCP XSim | Check the combined changes against the old directory and plane with stalls, invalidation, cancellation and retry. | 32,768/32,768 reads |
| [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · GCP XSim | Repeat the stress test with only the request predecode change. | 32,768/32,768 reads |
| [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · GCP XSim | Repeat the stress test with only the per-buffer fill comparison change. | 32,768/32,768 reads |
| [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · Verilator | Check grants, retry levels, plane state and responses against the prior version for 512 seeds. | 32,768/32,768 reads |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · GCP Icarus | Replay all 512 stress vectors on the predecode routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · GCP Icarus | Replay all 512 stress vectors on the fill routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · GCP Icarus | Replay all 512 stress vectors on the both routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · GCP Icarus | Replay all 512 stress vectors on the both_timing routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · GCP Icarus | Replay all 512 stress vectors on the both_cluster routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · GCP Icarus | Replay all 512 stress vectors on the fill_timing routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · GCP Icarus | Replay all 512 stress vectors on the pre_timing routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · GCP Icarus | Replay all 512 stress vectors on the onehot_timing routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · GCP Icarus | Replay all 512 stress vectors on the local_cluster routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · GCP Icarus | Replay all 512 stress vectors on the local_fill routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · GCP Icarus | Replay all 512 stress vectors on the local_both routed netlist with zero delay. | 32,768/32,768 reads |
| [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · GCP Icarus | Replay all 512 stress vectors on the local_pre routed netlist with zero delay. | 32,768/32,768 reads |
| [DIR-XSIM](../../runs/2026-12-30-directory/sim/xsim.log) · GCP XSim | Compare the previous and revised grant logic during stalls, queue drain and bypass. | 4,096/4,096 transfers |
| [DIR-RTL](../../runs/2026-12-30-directory/sim/verilator.log) · Verilator | Compare all grant payloads and active responses with the earlier directory on 64 seeds. | 4,096/4,096 transfers |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · GCP Vivado | At 100 MHz the directory probe met setup and hold with zero route errors. | 9,493/9,493 routable nets |
| [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · KV260 revB | Match the exact status and completion cycle of 64 seeds on physical hardware with synthetic flash responses. | 4,096/4,096 transfers |
| [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · Icarus Verilog | First selector route. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · Icarus Verilog | Global fanout repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) · Icarus Verilog | Targeted buffer repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 다중 플레인·LUN 중첩

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [NAND-BW-02](IP-NAND-BW-02.md) → V-NAND-BW-02

**신규 검증 · 시험 예정**

플레인 수만으로 독립 동작을 가정할 수 없다.

## 시험과 합격 기준

한 LUN을 정지시키고 독립·종속 주소를 혼합한다. 중복 명령 0건, 독립 경로 진행, 회복 후 응답 일치를 확인한다.

## 기존 시험을 조사할 출발점

[nand/N03](V-nand-N03.md) · [nand/N05](V-nand-N05.md) · [nand/N06](V-nand-N06.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md)

[상태 해석](../method.md)

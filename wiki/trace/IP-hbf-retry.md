# Retry a read at a different voltage

`IP-hbf-retry` · [Guide](../guide.md) · [Design status](../../index.html)

Check both host and device retries. At every step, verify the requested level, retry limit, final status and returned data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/retry)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-hbf-retry → [V-hbf-retry](V-hbf-retry.md)

Physical design · [hbf_rd_dir](PNR-hbf_rd_dir.md) · [hbf_rd_core](PNR-hbf_rd_core.md)

## Source and acceptance

[hbf_requirements.toml L90](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L90) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120)

Review the [subsystem test](SS-ECC.md) and [Needs evidence](V-hbf-retry.md) for this requirement.

## Read directory measurements · 2026-12-30

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [GCP XSim](../../runs/2026-12-30-directory/sim/xsim.log) | Compare the previous and revised grant logic during stalls, queue drain and bypass. | 4,096/4,096 transfers |
| [Verilator](../../runs/2026-12-30-directory/sim/verilator.log) | Compare all grant payloads and active responses with the earlier directory on 64 seeds. | 4,096/4,096 transfers |
| [Verilator](../../runs/2026-12-30-directory/sim/read.log) | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [Verilator](../../runs/2026-12-30-directory/sim/move.log) | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [Verilator](../../runs/2026-12-30-directory/sim/latency.log) | At idle, a cold 4 KiB read completed in 149 ns after subtracting the modeled 2,000 ns sense time. | 1/1 suite |
| [GCP Vivado](../../runs/2026-12-30-directory/fpga/route.rpt) | At 100 MHz the directory probe met setup and hold with zero route errors. | 9,493/9,493 routable nets |
| [KV260 revB](../../runs/2026-12-30-directory/fpga/board.log) | Match the exact status and completion cycle of 64 seeds on physical hardware with synthetic flash responses. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/onehot_gate.log) | First selector route. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/eco_gate.log) | Global fanout repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/focus_gate.log) | Targeted buffer repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |

[RTL, configuration and limits](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 읽기 전압을 바꿔 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `need/retry` → [검증 gap](V-hbf-retry.md)

## 판정할 조건

호스트와 베이스 다이 재시도를 각각 시험한다. 0x5 및 UECC에서 단계·최대 횟수·최종 데이터와 상태가 규정에 맞아야 한다.

## 출처

ontology/hbf_requirements.toml:90

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 57, 120

## 관련 설계 노트

- [읽기 도중 매핑 변경과 쓰기 지연](../retry.md) · HBF p. 19, 41, 60

- [검증 기록과 FPGA 적용 범위](../lab.md)

## 구현 기준선

`partial` · 호스트 및 장치 재시도 제어가 있다. 정정량이 높은 0x5 상태의 재시도 해석을 확정해야 한다.

- [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

## 추적

[시험·증거·보류 사유](V-hbf-retry.md) → [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

## FW 레지스터

[RDCFG](../fw/registers.md#rdcfg)

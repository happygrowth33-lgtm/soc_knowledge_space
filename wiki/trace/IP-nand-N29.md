# Coordinate retries between the host and device

`IP-nand-N29` · [Guide](../guide.md) · [Design status](../../index.html)

Check the read level and stopping rule for both retry modes. Report the final outcome to the right requester.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N29)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-nand-N29 → [V-nand-N29](V-nand-N29.md)

Physical design · [hbf_rd_dir](PNR-hbf_rd_dir.md) · [hbf_rd_core](PNR-hbf_rd_core.md)

## Source and acceptance

[hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38)

Review the [subsystem test](SS-ECC.md) and [Passed](V-nand-N29.md) for this requirement.

## Read directory measurements · 2026-12-30

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [GCP XSim](../../runs/2026-12-30-directory/sim/xsim.log) | Compare the previous and revised grant logic during stalls, queue drain and bypass. | 4,096/4,096 transfers |
| [Verilator](../../runs/2026-12-30-directory/sim/verilator.log) | Compare all grant payloads and active responses with the earlier directory on 64 seeds. | 4,096/4,096 transfers |
| [Verilator](../../runs/2026-12-30-directory/sim/read.log) | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [GCP Vivado](../../runs/2026-12-30-directory/fpga/route.rpt) | At 100 MHz the directory probe met setup and hold with zero route errors. | 9,493/9,493 routable nets |
| [KV260 revB](../../runs/2026-12-30-directory/fpga/board.log) | Match the exact status and completion cycle of 64 seeds on physical hardware with synthetic flash responses. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/onehot_gate.log) | First selector route. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/eco_gate.log) | Global fanout repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [Icarus Verilog](../../runs/2026-12-30-directory/sim/focus_gate.log) | Targeted buffer repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |

[RTL, configuration and limits](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 호스트·자동 판독 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `nand/N29` → [검증 pass](V-nand-N29.md)

## 판정할 조건

일반 판독에서는 자동 모드가 중간 0x6을 숨기고 호스트 모드는 다음 단계를 지정한다. 마지막 단계의 실패는 0x4다.

## 출처

docs/design/hbf_read.md:38

## 관련 설계 노트

- [읽기 도중 매핑 변경과 쓰기 지연](../retry.md) · HBF p. 19, 41, 60

## 구현 기준선

`full` · 고정 매핑의 모드 전환과 응답 규칙으로 범위를 제한했다.

- [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

## 추적

[시험·증거·보류 사유](V-nand-N29.md) → [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

## FW 레지스터

[RDCFG](../fw/registers.md#rdcfg)

## 관련 신규 조건

[NAND-ECC-03](IP-NAND-ECC-03.md) · [NAND-ECC-04](IP-NAND-ECC-04.md)

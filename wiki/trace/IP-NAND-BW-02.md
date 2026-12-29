# Overlap reads across independent planes

`IP-NAND-BW-02` · [Guide](../guide.md) · [Design status](../../index.html)

Stall one logical unit. Check that another unit can make progress while shared buses, buffers and busy planes have only one owner.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → IP-NAND-BW-02 → [V-NAND-BW-02](V-NAND-BW-02.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md) · [hbf_rd_dir](PNR-hbf_rd_dir.md)

## Source and acceptance

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Review the [subsystem test](SS-SUPPLY.md) and [Test planned](V-NAND-BW-02.md) for this requirement.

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

## 설계 기록 · 다중 플레인·LUN 중첩

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → NAND-BW-02 → [시험 예정](V-NAND-BW-02.md)

**신규 설계 조건 · 검토 초안**

공유 버스와 래치의 점유를 모델에 반영한다. busy 대상 중복 소유와 불법 multi-plane 조합을 차단하고 다른 LUN은 진행시킨다.

## 근거와 적용 판본

[프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[nand/N03](IP-nand-N03.md) · [nand/N05](IP-nand-N05.md) · [nand/N06](IP-nand-N06.md)

검토할 코드 · [rtl/hbf/hbf_cmd.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_cmd.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [MAXDLU](../fw/registers.md#maxdlu) · [WRCFG](../fw/registers.md#wrcfg)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-BW-02.md) → [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md)

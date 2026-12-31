# Coordinate retries between the host and device

**Micro Architecture Planning** · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md)

`V-nand-N29` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the read level and stopping rule for both retry modes. Report the final outcome to the right requester.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N29)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-nand-N29](IP-nand-N29.md) → V-nand-N29

## Source and evidence

[hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-SLICE0](../../runs/2026-12-31-slice0/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-SLICEQ](../../runs/2026-12-31-sliceq/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-PICK0](../../runs/2026-12-31-pick0/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-CAPQ](../../runs/2026-12-31-capq/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-TAGQ](../../runs/2026-12-31-tagq/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-DUOQ](../../runs/2026-12-31-duoq/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-TILEQ](../../runs/2026-12-31-tileq/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-TILE](../../runs/2026-12-31-tile/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-DIRECT](../../runs/2026-12-31-direct/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-RESET](../../runs/2026-12-31-reset/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-STRESS](../../runs/2026-12-30-cloud/fpga/board.log) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [K26-GRANT](../../runs/2026-12-30-directory/fpga/board.log) | Component | Checked the requested read level on 64 buffers under stalls. | This probe did not inject a bad fill or exhaust the retry limit. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Scenario | 16 synthetic plane outcomes and four host invalidations. | Verify the returned payload and terminal status at the host interface. |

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

## 설계 기록 · 호스트·자동 판독 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [nand/N29](IP-nand-N29.md) → V-nand-N29

**검증 기준선 · pass**

지정한 세부 조건 충족 · 오류 정정·재시도

모드 비트와 재시도 한계를 바꾸고 단계별 상태를 대조한다. 매핑 변경은 별도 시험한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/retry_2226_2 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2226_2 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2341 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2341 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2341 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2341 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2380 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2380 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2226_3 | test/tb/hbf_csr/test_regs.py::settings_reach_their_places | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/retry |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

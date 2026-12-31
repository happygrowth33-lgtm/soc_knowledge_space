# Retry a read at a different voltage

**Micro Architecture Planning** · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md)

`V-hbf-retry` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check both host and device retries. At every step, verify the requested level, retry limit, final status and returned data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/retry)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-hbf-retry](IP-hbf-retry.md) → V-hbf-retry

## Source and evidence

[hbf_requirements.toml L90](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L90) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-SLICE0](../../runs/2026-12-31-slice0/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-SLICEQ](../../runs/2026-12-31-sliceq/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-PICK0](../../runs/2026-12-31-pick0/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-CAPQ](../../runs/2026-12-31-capq/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-TAGQ](../../runs/2026-12-31-tagq/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-DUOQ](../../runs/2026-12-31-duoq/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-TILEQ](../../runs/2026-12-31-tileq/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-TILE](../../runs/2026-12-31-tile/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-DIRECT](../../runs/2026-12-31-direct/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-RESET](../../runs/2026-12-31-reset/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-STRESS](../../runs/2026-12-30-cloud/fpga/board.log) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [K26-GRANT](../../runs/2026-12-30-directory/fpga/board.log) | Component | Checked stage propagation during 4,096 transfers. | Exercise retry decisions and physical voltage selection. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Scenario | Checked retry decisions in 16 controlled plane outcomes, including writer contention. | Measure voltage changes on a flash device and check returned bytes. |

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
| [CLOUD-LAT](../../runs/2026-12-30-cloud/sim/lat.log) · Verilator | Measure idle read overhead at a 1 ns RTL clock, excluding modeled sense time. | 1/1 suite |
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
| [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · Verilator | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [DIR-LATENCY](../../runs/2026-12-30-directory/sim/latency.log) · Verilator | At idle, a cold 4 KiB read completed in 149 ns after subtracting the modeled 2,000 ns sense time. | 1/1 suite |
| [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · GCP Vivado | At 100 MHz the directory probe met setup and hold with zero route errors. | 9,493/9,493 routable nets |
| [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · KV260 revB | Match the exact status and completion cycle of 64 seeds on physical hardware with synthetic flash responses. | 4,096/4,096 transfers |
| [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · Icarus Verilog | First selector route. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · Icarus Verilog | Global fanout repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) · Icarus Verilog | Targeted buffer repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 읽기 전압을 바꿔 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [need/retry](IP-hbf-retry.md) → V-hbf-retry

**검증 기준선 · gap**

일부 경로만 확인 · 호스트 및 장치 재시도 제어가 있다. 정정량이 높은 0x5 상태의 재시도 해석을 확정해야 한다.

호스트와 베이스 다이 재시도를 각각 시험한다. 0x5 및 UECC에서 단계·최대 횟수·최종 데이터와 상태가 규정에 맞아야 한다.

[별도 HBF RTL 검토](../lab.md) · open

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
| clause/retry_5086 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_5086 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_5094 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_5094 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_1389 | test/tb/hbf/test_hbf_read.py::stages_ahead | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_1389 | test/tb/hbf/test_hbf_read.py::stages_ahead | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/retry |
| clause/retry_2226_3 | test/tb/hbf_csr/test_regs.py::settings_reach_their_places | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/retry |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

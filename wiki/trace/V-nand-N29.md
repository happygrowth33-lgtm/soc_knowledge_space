# Coordinate retries between the host and device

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

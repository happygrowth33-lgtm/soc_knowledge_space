# Send each command to the right destination

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`V-hbf-types` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/types)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-hbf-types](IP-hbf-types.md) → V-hbf-types

## Source and evidence

[hbf_requirements.toml L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L46) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_route](PNR-hbf_route.md) · Block accepted<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## 설계 기록 · AxUSER의 명령 종류 구분

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [need/types](IP-hbf-types.md) → V-hbf-types

**검증 기준선 · gap**

결과 없음 1건

AxUSER별 플래시·스크래치패드·관리 요청과 예약값에 대해 올바른 분기, 응답 유형 및 미지원 오류를 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/types_1388 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/types |
| clause/types_1388 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/types |
| clause/types_1380 | test/tb/hbf_csr/test_cmd.py::unknown | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/types |
| clause/types_1382 | test/tb/hbf_csr/test_cmd.py::unknown | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/types |
| clause/types_1379 | test/tb/hbf_csr/test_route.py::flash_alone | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/types |
| clause/types_1381 | test/tb/hbf_csr/test_route.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/types |
| clause/types_1414 | test/tb/hbf_wr/test_hbf_wr.py::fields | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/types |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

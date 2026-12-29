# Prepare the flash before serving requests

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-hbf-nand_init` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Initialize the core dies and rebuild the required mapping state. Keep user traffic out until the channel is ready.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/nand_init)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-hbf-nand_init](IP-hbf-nand_init.md) → V-hbf-nand_init

## Source and evidence

[hbf_requirements.toml L184](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L184) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84) · [HBF 0.7.0 p.123](../../raw/hbf.pdf#page=123)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · 전원 인가 후 NAND 초기화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [need/nand_init](IP-hbf-nand_init.md) → V-hbf-nand_init

**검증 기준선 · gap**

일부 경로만 확인 · 초기화 상태기가 있으나 연속 기동에서 응답 없는 테이블 플레인이 겹치는 예외가 남는다.

전원 인가 직후 불량표와 매핑을 복원한다. 연속 기동·무응답·기록 중단에서 준비 전 접근 차단 및 복원 또는 실패 보고를 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/nand_init_3094 | test/tb/hbf_csr/test_route.py::not_ready | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/nand_init |
| clause/nand_init_3607 | test/tb/hbf_die/test_rst.py::test_rst_heat | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/nand_init |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
python tb/hbf_die/run.py rst NCH=3
```

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)

# Save the mapping before shutdown

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`V-hbf-stop` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Stop accepting work, finish pending operations and save the mapping. Verify the shutdown status and recovered data at the next boot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/stop)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-hbf-stop](IP-hbf-stop.md) → V-hbf-stop

## Source and evidence

[hbf_requirements.toml L285](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L285) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · 정상 종료와 테이블 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [need/stop](IP-hbf-stop.md) → V-hbf-stop

**검증 기준선 · gap**

근거 부족 1건 · 입력 변경 4건

종료 시 신규 요청을 차단하고 미완료 명령과 메타데이터 저장을 마친다. 재시작 시 복원값과 종료 상태를 대조한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/stop_3088 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/stop |
| clause/stop_3094 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/stop |
| clause/stop_3074 | test/tb/hbf_csr/test_route.py::not_ready | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/stop |
| clause/stop_3074 | test/tb/hbf_csr/test_route.py::on_and_off | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/stop |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)

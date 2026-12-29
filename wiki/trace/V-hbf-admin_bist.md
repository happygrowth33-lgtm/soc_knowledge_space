# Run a built-in memory test

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md) · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`V-hbf-admin_bist` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check pattern writes, scanning, fault detection and reporting against the vendor test plan. Record the decision if the feature is omitted.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/admin_bist)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-hbf-admin_bist](IP-hbf-admin_bist.md) → V-hbf-admin_bist

## Source and evidence

[hbf_requirements.toml L216](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L216) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47) · [HBF 0.7.0 p.48](../../raw/hbf.pdf#page=48) · [HBF 0.7.0 p.104](../../raw/hbf.pdf#page=104) · [HBF 0.7.0 p.105](../../raw/hbf.pdf#page=105)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[optional](PNR-optional.md) · Separate scope

## 설계 기록 · 내장 자가 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [need/admin_bist](IP-hbf-admin_bist.md) → V-hbf-admin_bist

**검증 기준선 · deferred**

미채택 옵션 · 0x07 명령을 미지원으로 거부한다. 명령 거부 시험은 BIST 수행을 검증하지 않는다.

지원 형식의 패턴 쓰기·스캔·결함 검출과 결과 보고를 제조사 기준으로 확인한다. 미채택 시 공식 범위 제외를 기록한다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_bist_1697 | test/tb/hbf_csr/test_cmd.py::bist_and_capacity | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_bist |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
```

## 관련 배치·배선

[optional · 별도 판정](PNR-optional.md)

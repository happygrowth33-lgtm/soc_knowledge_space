# Limit a write test to its selected range

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`IP-sys-S19` · [Guide](../guide.md) · [Design status](../../index.html)

Write and read the selected test pattern and compare the data outside the test region before and after.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S19)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S19 → [V-sys-S19](V-sys-S19.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L27)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S19.md) for this requirement.

## 설계 기록 · 범위 지정 기록·판독 자가시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S19` → [검증 gap](V-sys-S19.md)

## 판정할 조건

허용된 블록에만 패턴을 기록하고 정상 ECC·스크램블 경로를 거쳐 판독한 후 실패 주소와 오류 수를 보고한다.

## 출처

HBF_TEST.L27.1

## 구현 기준선

`absent` · 어레이 경로와 연결되는 자가시험 엔진이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S19.md) → [missing · 별도 판정](PNR-missing.md)

# Run a read-only health check

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`IP-sys-S20` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm that a diagnostic read reports faults without changing stored data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S20)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S20 → [V-sys-S20](V-sys-S20.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L28)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S20.md) for this requirement.

## 설계 기록 · 비파괴 읽기 상태 검사

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S20` → [검증 gap](V-sys-S20.md)

## 판정할 조건

읽기 검사 전후 매체 내용이 같고 64 B별 정정 셀 분포와 유실 페이지 수가 주입 내역과 일치한다.

## 출처

HBF_TEST.L28.1

## 구현 기준선

`absent` · 기존 개별 ECC 시험과 제품 진단 기능을 구분했다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S20.md) → [missing · 별도 판정](PNR-missing.md)

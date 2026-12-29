# Prevent a destructive self-test during normal use

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`IP-sys-S18` · [Guide](../guide.md) · [Design status](../../index.html)

Require explicit authorization and exclusive access before a test can modify stored data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S18)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S18 → [V-sys-S18](V-sys-S18.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L24) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S18.md) for this requirement.

## 설계 기록 · 파괴성 자가시험의 실행 승인과 배타성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S18` → [검증 gap](V-sys-S18.md)

## 판정할 조건

지원 BIST만 유휴 채널에서 시작한다. 일반 I/O가 진행 중이거나 다른 BIST가 실행 중이면 충돌 응답을 반환하고 데이터가 변경되지 않는다.

## 출처

HBF07.p047.b01.s01 · HBF07.p047.b01.s02 · HBF_TEST.L24.2

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 47

## 구현 기준선

`absent` · 현재 모든 타입을 거부하므로 실행 기능은 미구현이다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S18.md) → [missing · 별도 판정](PNR-missing.md)

# Prevent a destructive self-test during normal use

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`V-sys-S18` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Require explicit authorization and exclusive access before a test can modify stored data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S18)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S18](IP-sys-S18.md) → V-sys-S18

## Source and evidence

[hbf_test.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L24) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 파괴성 자가시험의 실행 승인과 배타성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S18](IP-sys-S18.md) → V-sys-S18

**검증 기준선 · gap**

현재 모든 타입을 거부하므로 실행 기능은 미구현이다.

ADMIN 0x07의 지원·미지원 타입과 경합·중단을 주입하고 일반 요청과 완료 통지를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

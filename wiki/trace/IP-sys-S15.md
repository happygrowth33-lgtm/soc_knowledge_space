# Select one channel through the IEEE 1500 port

**Micro Architecture Planning** · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`IP-sys-S15` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise each instruction and verify that only the addressed channel responds.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S15)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S15 → [V-sys-S15](V-sys-S15.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S15.md) for this requirement.

## 설계 기록 · IEEE 1500 명령 선택과 채널 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S15` → [검증 gap](V-sys-S15.md)

## 판정할 조건

14비트 WIR의 단일·절반·사분·전체 선택과 16개 WSO의 비트 순서가 표와 일치하고 비선택 채널에 부작용이 없어야 한다.

## 출처

HBF07.p019.b15.s01 · HBF_TEST.L14.1 · HBF_TEST.L14.2

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`absent` · 내부 설계안에만 있다. 실제 테스트 포트는 미채택 상태다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S15.md) → [missing · 별도 판정](PNR-missing.md)

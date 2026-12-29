# Meet timing after rerouting a damaged wire

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T18` · [Guide](../guide.md) · [Design status](../../index.html)

Measure delay and throughput along the repaired path at the worst supported operating conditions.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T18)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T18 → [V-tsv-T18](V-tsv-T18.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T18.md) for this requirement.

## 설계 기록 · 수리 후 처리량과 배선 지연

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T18` → [검증 gap](V-tsv-T18.md)

## 판정할 조건

내부 목표인 1 GHz에서 예비선 경로까지 타이밍을 만족하고 모든 그룹 단일 불량 조건에서 채널당 192 GB/s를 유지한다.

## 출처

HBF_TEST.L34.1 · HBF_TEST.L35.1

## 구현 기준선

`absent` · 무복구 경로의 성능과 디지털 시뮬레이션 주기는 이 조건을 입증하지 않는다.

- [rtl/hbf/hbf_die_pins.sv L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L58)

## 추적

[시험·증거·보류 사유](V-tsv-T18.md) → [missing · 별도 판정](PNR-missing.md)

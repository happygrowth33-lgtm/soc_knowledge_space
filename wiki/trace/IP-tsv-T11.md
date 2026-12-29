# Evaluate one spare for every 32 signals

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T11` · [Guide](../guide.md) · [Design status](../../index.html)

Test every single failure in each proposed group and record the cost of the extra wires.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T11)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T11 → [V-tsv-T11](V-tsv-T11.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T11.md) for this requirement.

## 설계 기록 · 32개 신호당 예비선 한 개 배정

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T11` → [검증 gap](V-tsv-T11.md)

## 판정할 조건

내부 32+1 안을 채택하면 방향·코어 채널별 그룹과 마지막 불완전 그룹에 예비선이 하나씩 있어야 한다.

## 출처

HBF_TEST.L30.1 · HBF_TEST.L34.1

## 구현 기준선

`absent` · 내부 제안이며 OCP에서 정한 선 개수가 아니다. 실제 본딩 맵은 미확정이다.

- [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)
- [rtl/hbf/hbf_base_die.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L107)

## 추적

[시험·증거·보류 사유](V-tsv-T11.md) → [missing · 별도 판정](PNR-missing.md)

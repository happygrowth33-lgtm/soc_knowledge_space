# Read the repair map even when a path has failed

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T16` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the device can reach the map before it has applied the repairs described in that map.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T16)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T16 → [V-tsv-T16](V-tsv-T16.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_boot.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L5) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T16.md) for this requirement.

## 설계 기록 · 복구 표 자체의 부팅 의존성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T16` → [검증 gap](V-tsv-T16.md)

## 판정할 조건

TSV가 망가져 일반 NAND 표를 읽지 못해도 복구 표를 확보하거나 안전하게 기동을 중지한다.

## 출처

HBF_TEST.L30.3 · rtl/hbf/hbf_boot.sv:5

## 구현 기준선

`unknown` · NAND에서 표를 읽기 전에 선 복구가 필요한 순환 의존성을 해소해야 한다.

- [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

## 추적

[시험·증거·보류 사유](V-tsv-T16.md) → [missing · 별도 판정](PNR-missing.md)

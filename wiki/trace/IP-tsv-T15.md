# Load the repair map before normal traffic

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T15` · [Guide](../guide.md) · [Design status](../../index.html)

Power up with a known repair map and verify the first command uses the repaired lanes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T15)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T15 → [V-tsv-T15](V-tsv-T15.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T15.md) for this requirement.

## 설계 기록 · 전원 인가 시 복구 표 선적용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T15` → [검증 gap](V-tsv-T15.md)

## 판정할 조건

기동 때마다 TSV 검사 및 복구 표 적용이 완료된 후에만 첫 OP_RESET과 NAND 접근을 허용한다.

## 출처

HBF_TEST.L30.3 · HBF_TEST.L30.6

## 구현 기준선

`absent` · NAND 표와 분리된 초기 매핑 로드 경로가 필요하다.

- [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390)

## 추적

[시험·증거·보류 사유](V-tsv-T15.md) → [missing · 별도 판정](PNR-missing.md)

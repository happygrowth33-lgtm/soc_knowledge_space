# Protect sensitive structures near the bonds

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`IP-tsv-T26` · [Guide](../guide.md) · [Design status](../../index.html)

Check stress keep-out areas and bond alignment against the assembly limits.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T26)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T26 → [V-tsv-T26](V-tsv-T26.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T26.md) for this requirement.

## 설계 기록 · 응력 금지영역과 본딩 정렬

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T26` → [검증 gap](V-tsv-T26.md)

## 판정할 조건

공정 지정 금지영역과 본딩 오차를 적용해도 모든 활성·예비 위치에서 이격·겹침 규칙을 만족한다.

## 출처

HBF_TEST.L34.1

## 구현 기준선

`unknown` · 금지영역·휨·본딩 오차 규격이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T26.md) → [package · 별도 판정](PNR-package.md)

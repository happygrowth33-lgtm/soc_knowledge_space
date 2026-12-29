# Fit the base die and link modules in the package

**Micro Architecture Planning** · [MA-AREA · Floorplan envelopes](../microarchitecture/MA-AREA.md)

`IP-hbf-outline` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the 16 × 10.975 mm outline and four groups of four UCIe modules with the final placement and bump coordinates.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/outline)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-hbf-outline → [V-hbf-outline](V-hbf-outline.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_requirements.toml L323](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L323) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [HBF 0.7.0 p.111](../../raw/hbf.pdf#page=111)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-hbf-outline.md) for this requirement.

## 설계 기록 · 베이스 다이 크기와 모듈 배치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `need/outline` → [검증 gap](V-hbf-outline.md)

## 판정할 조건

베이스 다이 16 × 10.975 mm 및 한 변의 UCIe 4개씩 4그룹을 최종 배치 도면·범프 좌표와 대조한다.

## 출처

ontology/hbf_requirements.toml:323

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 16, 110, 111

## 구현 기준선

`partial` · 블록 배치와 다이 계획이 있다. 전체 적층 치수와 최종 배치는 미확인이다.

- [docs/hbf_base_die.md L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/hbf_base_die.md#L1)

## 추적

[시험·증거·보류 사유](V-hbf-outline.md) → [package · 별도 판정](PNR-package.md)

## 관련 신규 조건

[UCIE-BUMP](IP-UCIE-BUMP.md)

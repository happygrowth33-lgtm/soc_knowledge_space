# Fit the base die and link modules in the package

**Micro Architecture Planning** · [MA-AREA · Floorplan envelopes](../microarchitecture/MA-AREA.md)

`V-hbf-outline` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the 16 × 10.975 mm outline and four groups of four UCIe modules with the final placement and bump coordinates.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/outline)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-hbf-outline](IP-hbf-outline.md) → V-hbf-outline

## Source and evidence

[hbf_requirements.toml L323](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L323) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [HBF 0.7.0 p.111](../../raw/hbf.pdf#page=111)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 베이스 다이 크기와 모듈 배치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [need/outline](IP-hbf-outline.md) → V-hbf-outline

**검증 기준선 · gap**

일부 경로만 확인 · 블록 배치와 다이 계획이 있다. 전체 적층 치수와 최종 배치는 미확인이다.

베이스 다이 16 × 10.975 mm 및 한 변의 UCIe 4개씩 4그룹을 최종 배치 도면·범프 좌표와 대조한다.

[별도 HBF RTL 검토](../lab.md) · part

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

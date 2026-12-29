# Protect sensitive structures near the bonds

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`V-tsv-T26` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check stress keep-out areas and bond alignment against the assembly limits.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T26)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T26](IP-tsv-T26.md) → V-tsv-T26

## Source and evidence

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 응력 금지영역과 본딩 정렬

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T26](IP-tsv-T26.md) → V-tsv-T26

**검증 기준선 · gap**

금지영역·휨·본딩 오차 규격이 필요하다.

제작사 설계 규칙과 실측 정렬 분포로 레이아웃 및 조립 단면을 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

# Estimate how spare wires affect stack yield

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`V-tsv-T28` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare repair coverage and assembly yield for the proposed spare allocation using measured fault patterns.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T28)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T28](IP-tsv-T28.md) → V-tsv-T28

## Source and evidence

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 적층 수율과 예비선 정책

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T28](IP-tsv-T28.md) → V-tsv-T28

**검증 기준선 · gap**

독립 결함 가정만으로는 수리 수율을 확정할 수 없다.

웨이퍼·다이·스택별 불량 지도에 예비 정책을 재생하고 실제 양산 로트 결과와 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

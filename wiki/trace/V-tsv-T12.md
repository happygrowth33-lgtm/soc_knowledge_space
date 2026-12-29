# Apply the same repair at both ends

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T12` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the shift mapping on both dies and repeat the data test after repair.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T12)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T12](IP-tsv-T12.md) → V-tsv-T12

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 시프트 복구의 양단 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T12](IP-tsv-T12.md) → V-tsv-T12

**검증 기준선 · gap**

수신 역변환과 송신 선택기 모두 필요하다.

첫·중간·마지막·예비선 고장을 각각 넣고 정상·복구 패턴을 양방향으로 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

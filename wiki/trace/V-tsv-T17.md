# Keep a valid repair map through an interrupted update

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T17` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Cut power while saving the table. Recover a complete version on the next boot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T17)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T17](IP-tsv-T17.md) → V-tsv-T17

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 복구 표 갱신의 원자성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T17](IP-tsv-T17.md) → V-tsv-T17

**검증 기준선 · gap**

전원 상실 시의 합의 절차와 맵 오류 검출 규칙이 필요하다.

준비·커밋·재개 단계별로 중단하고 양단 버전·유효성·첫 전송의 일치를 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

# Match each broken wire to a spare

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T10` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check that the repair table assigns no spare twice and reports unmapped faults.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T10)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T10](IP-tsv-T10.md) → V-tsv-T10

## Source and evidence

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 불량선과 예비선의 대응표

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T10](IP-tsv-T10.md) → V-tsv-T10

**검증 기준선 · gap**

활성 신호 경로만 존재한다. 예비선 선택기와 매핑 표는 미구현이다.

코어와 베이스가 사용하는 선번표를 독립적으로 추출하고 각 비트의 연결을 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

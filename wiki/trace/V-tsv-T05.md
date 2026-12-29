# Detect open and stuck wires

`V-tsv-T05` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise both signal values on every path and verify that the diagnostic identifies opens and stuck signals.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T05)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T05](IP-tsv-T05.md) → V-tsv-T05

Physical design · [missing](PNR-missing.md)

## 설계 기록 · 단선과 고정값 고장 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T05](IP-tsv-T05.md) → V-tsv-T05

**검증 기준선 · gap**

정상 RTL의 비트 전달 시험에는 물리 결함이 주입되지 않았다.

양방향 walking 1·0을 적용하고 각 위치의 고장을 하나씩 주입해 검출 누락을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

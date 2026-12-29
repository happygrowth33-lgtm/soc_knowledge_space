# Locate a failed vertical wire

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`V-tsv-T04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Inject a fault between the base and core dies. The reported position must match the injected wire.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T04)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T04](IP-tsv-T04.md) → V-tsv-T04

## Source and evidence

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 베이스·코어 사이 불량 TSV 위치 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T04](IP-tsv-T04.md) → V-tsv-T04

**검증 기준선 · gap**

기존 체인은 레지스터와 FIFO만 제공한다. 실제 TSV 결함 검출기가 필요하다.

공급사 선번표와 주입 위치 및 검출 목록을 대조한다. 정상 표본의 오검출도 집계한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

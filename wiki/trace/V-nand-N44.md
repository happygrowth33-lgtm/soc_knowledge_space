# Protect adjacent cells during programming

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`V-nand-N44` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check neighboring pages after a write, a failed program and an interrupted program.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N44)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N44](IP-nand-N44.md) → V-nand-N44

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 인접 셀 프로그램 교란과 부분 손상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N44](IP-nand-N44.md) → V-nand-N44

**검증 기준선 · gap**

독립 오류만으로는 공간 상관 고장을 판정할 수 없다.

최악 패턴과 인접 페이지 교차 기록으로 마모·온도별 변화량을 실측한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)

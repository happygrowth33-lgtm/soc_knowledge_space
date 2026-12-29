# Retain data at high temperature

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`V-nand-N40` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure retention on powered devices at the specified temperature and wear level.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N40)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N40](IP-nand-N40.md) → V-nand-N40

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 고온 대기 중 데이터 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N40](IP-nand-N40.md) → V-nand-N40

**검증 기준선 · gap**

코어 다이 보존 인증 결과가 필요하다.

초기 및 마모 시료에 패턴을 기록하고 온도·전원·유지 시간을 기록한 뒤 전수 판독한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)

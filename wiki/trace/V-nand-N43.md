# Allow enough time to recover from read disturb

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`V-nand-N43` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Keep a safety margin between the warning threshold and the measured disturbance limit.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N43)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N43](IP-nand-N43.md) → V-nand-N43

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 읽기 교란 한계와 리프레시 여유

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N43](IP-nand-N43.md) → V-nand-N43

**검증 기준선 · gap**

카운터는 있다. 공급사 교란 곡선과 최악 부하 여유가 필요하다.

집중 읽기와 인접 워드라인 관찰을 병행해 한계와 경보 이후 최악 대기시간을 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)

# Measure errors that remain after correction

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`V-nand-N33` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Report the observed error rate, sample size and confidence bound for the target workload.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N33)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-nand-N33](IP-nand-N33.md) → V-nand-N33

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 정정 후 비트 오류율 한계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [nand/N33](IP-nand-N33.md) → V-nand-N33

**검증 기준선 · gap**

단일 디코더 회귀로는 이 희귀 오류율을 입증할 수 없다.

전송 비트 수와 미검출·복구 불가 비트 수, 가속 모델, 신뢰 상한과 대표 로트를 제출한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)

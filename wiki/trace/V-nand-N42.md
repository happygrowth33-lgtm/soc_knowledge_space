# Notify the host as the device wears out

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-nand-N42` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Verify the life estimate and warnings near the endurance limit and document the end-of-life policy.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N42)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N42](IP-nand-N42.md) → V-nand-N42

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 수명 종료와 호스트 경보 정책

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N42](IP-nand-N42.md) → V-nand-N42

**검증 기준선 · gap**

레지스터는 있다. 제품별 내구성, 연령 정보와 호스트 정책은 미확인이다.

실제 워크로드의 쓰기 증폭을 반영해 수명을 추산하고 경계에서 경보·교체 절차를 시험한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [system · 별도 판정](PNR-system.md)

# Keep connections intact through thermal cycling

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`V-tsv-T27` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure continuity and resistance before and after temperature cycling.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T27)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T27](IP-tsv-T27.md) → V-tsv-T27

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 열 사이클 후 접속 신뢰성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T27](IP-tsv-T27.md) → V-tsv-T27

**검증 기준선 · gap**

노화로 인한 신규 고장과 출하 시 불량을 분리할 필요가 있다.

공정별 데이지체인 시료를 전후 비교하고 응력 후 수리 잔량과 불량 위치를 보고한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

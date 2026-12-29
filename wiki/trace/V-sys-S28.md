# Trace each die through assembly

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S28` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Record screening results, die identity and assembly stage so a failed stack can be traced to its components.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S28)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-sys-S28](IP-sys-S28.md) → V-sys-S28

## Source and evidence

[HBF 0.7.0 p.17](../../raw/hbf.pdf#page=17)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 다이별 선별과 적층 단계별 추적

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [sys/S28](IP-sys-S28.md) → V-sys-S28

**검증 기준선 · gap**

적층 전 양품 다이 선별과 조립 후 검사 자료가 필요하다.

불량 다이 표본을 선택해 최종 패키지에서 웨이퍼 검사까지 역추적하고 누락·중복을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

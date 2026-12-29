# Test the worst combined operating conditions

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S29` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure timing, voltage and temperature together under the most demanding supported workload.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S29)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-sys-S29](IP-sys-S29.md) → V-sys-S29

## Source and evidence

[soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295) · [soc.md L373](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L373)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원·열·타이밍 동시 최악 조건

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [sys/S29](IP-sys-S29.md) → V-sys-S29

**검증 기준선 · gap**

개별 블록 합성과 단독 열 모델만으로는 패키지 조건이 닫히지 않는다.

동일 워크로드의 전류, 적층 열 해석과 전압 강하 반영 STA를 동일한 설계 버전에 묶어 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

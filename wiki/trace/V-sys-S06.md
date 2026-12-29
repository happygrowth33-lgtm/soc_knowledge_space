# Handle a brief drop in supply voltage

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`V-sys-S06` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Inject a brownout, block reverse current and verify a clean recovery without stale commands.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S06)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S06](IP-sys-S06.md) → V-sys-S06

## Source and evidence

[hbf_die.md L164](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L164) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 순간 저전압과 역급전 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S06](IP-sys-S06.md) → V-sys-S06

**검증 기준선 · gap**

동기화·격리 구조는 있다. 전원 의도 파일과 실물 강하 파형 검증이 필요하다.

전원 도메인별 전압 강하와 리셋 순서를 교차한 전원 인지 시뮬레이션 및 보드 시험을 수행한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

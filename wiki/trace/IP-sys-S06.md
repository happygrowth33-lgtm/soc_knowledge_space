# Handle a brief drop in supply voltage

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`IP-sys-S06` · [Guide](../guide.md) · [Design status](../../index.html)

Inject a brownout, block reverse current and verify a clean recovery without stale commands.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S06)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S06 → [V-sys-S06](V-sys-S06.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L164](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L164) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S06.md) for this requirement.

## 설계 기록 · 순간 저전압과 역급전 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S06` → [검증 gap](V-sys-S06.md)

## 판정할 조건

일부 전원만 떨어져도 비인가 도메인에서 유효 명령이나 쓰기 응답이 생성되지 않고 복귀 후 오래된 거래가 남지 않는다.

## 출처

HBF07.p082.b04.s01 · docs/design/hbf_die.md:164

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 82

## 구현 기준선

`partial` · 동기화·격리 구조는 있다. 전원 의도 파일과 실물 강하 파형 검증이 필요하다.

- [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)
- [rtl/hbf/hbf_sync_iso.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_iso.sv#L1)

## 추적

[시험·증거·보류 사유](V-sys-S06.md) → [package · 별도 판정](PNR-package.md)

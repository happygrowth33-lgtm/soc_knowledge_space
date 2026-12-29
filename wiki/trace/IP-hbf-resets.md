# Protect data across external resets

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-hbf-resets` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise each reset while requests are in flight. Preserve persistent data and keep stale responses out of the next session.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/resets)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-hbf-resets → [V-hbf-resets](V-hbf-resets.md)

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_requirements.toml L267](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L267) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-hbf-resets.md) for this requirement.

## 설계 기록 · 외부 리셋과 데이터 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `need/resets` → [검증 gap](V-hbf-resets.md)

## 판정할 조건

외부 리셋의 종류와 순서별로 진행 중인 요청·상태·영속 데이터를 확인한다. 대상 외 채널 간섭 및 이전 응답 혼입은 허용하지 않는다.

## 출처

ontology/hbf_requirements.toml:267

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 20, 82

## 구현 기준선

`full` · 채널, 링크, 어댑터 리셋을 분리한다.

- [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)
- [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)

## 추적

[시험·증거·보류 사유](V-hbf-resets.md) → [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

# Locate a failed vertical wire

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T04` · [Guide](../guide.md) · [Design status](../../index.html)

Inject a fault between the base and core dies. The reported position must match the injected wire.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T04)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T04 → [V-tsv-T04](V-tsv-T04.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T04.md) for this requirement.

## 설계 기록 · 베이스·코어 사이 불량 TSV 위치 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T04` → [검증 gap](V-tsv-T04.md)

## 판정할 조건

필수 신호선의 단일 불량을 검출하고 스택·채널·방향·그룹·선 번호로 위치를 특정할 수 있어야 한다.

## 출처

HBF07.p015.b15.s01 · HBF07.p019.b12.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 19

## 구현 기준선

`absent` · 기존 체인은 레지스터와 FIFO만 제공한다. 실제 TSV 결함 검출기가 필요하다.

- [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102)
- [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)

## 추적

[시험·증거·보류 사유](V-tsv-T04.md) → [missing · 별도 판정](PNR-missing.md)

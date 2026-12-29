# Notify the host as the device wears out

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-nand-N42` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the life estimate and warnings near the endurance limit and document the end-of-life policy.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N42)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N42 → [V-nand-N42](V-nand-N42.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [system](PNR-system.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N42.md) for this requirement.

## 설계 기록 · 수명 종료와 호스트 경보 정책

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N42` → [검증 gap](V-nand-N42.md)

## 판정할 조건

10년 또는 내구성 지표 100% 중 먼저 도달하는 조건을 추적하고 한계 접근 전에 호스트가 승인된 보전 조치를 수행한다.

## 출처

HBF07.p106.b02.s01 · HBF07.p106.b02.s06

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 구현 기준선

`partial` · 레지스터는 있다. 제품별 내구성, 연령 정보와 호스트 정책은 미확인이다.

- [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280)
- [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)

## 추적

[시험·증거·보류 사유](V-nand-N42.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [system · 별도 판정](PNR-system.md)

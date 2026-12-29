# Preserve the full 14-bit transaction ID

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-3366.4` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise all ID bits and reuse the same number on different ports. Each response must match the correct request.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.4)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3366.4 → [V-ucie-3366.4](V-ucie-3366.4.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3366.4.md) for this requirement.

## 설계 기록 · 14비트 ID

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3366.4` → [검증 gap](V-ucie-3366.4.md)

## 판정할 조건

표준 상대방과 하위 10비트가 같은 16가지 상위 ID를 교차하여 14비트 ID 보존과 응답 귀속을 확인한다.

## 출처

HBF v0.7 · L3366 · HBF07.p078.b13.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`partial` · 기본 10비트 ID와 FLEX 상위 4비트를 합친 내부 형식이다.

- [rtl/link/hbf_link_core.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L123)
- [rtl/link/hbf_link_core.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L160)

## 추적

[시험·증거·보류 사유](V-ucie-3366.4.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

## 관련 신규 조건

[UCIE-AXI](IP-UCIE-AXI.md)

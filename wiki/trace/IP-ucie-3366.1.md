# Exchange the first HBF Sync message

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-3366.1` · [Guide](../guide.md) · [Design status](../../index.html)

After profile negotiation, verify that both ends send and recognize Sync before normal traffic starts.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.1)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3366.1 → [V-ucie-3366.1](V-ucie-3366.1.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3366.1.md) for this requirement.

## 설계 기록 · Sync 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3366.1` → [검증 gap](V-ucie-3366.1.md)

## 판정할 조건

HBF Profile 독립 상대와 협상하고 첫 Sync 메시지의 인코딩, 수신 처리, 누락 시 동작을 확인한다.

## 출처

HBF v0.7 · L3366 · HBF07.p078.b10.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`absent` · Basic Profile 이외의 상대에서는 준비가 차단된다.

- [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

## 추적

[시험·증거·보류 사유](V-ucie-3366.1.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

## 관련 신규 조건

[UCIE-AOU](IP-UCIE-AOU.md) · [UCIE-GOLD](IP-UCIE-GOLD.md)

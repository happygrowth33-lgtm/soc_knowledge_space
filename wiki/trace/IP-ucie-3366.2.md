# Keep all eight SYNC bits intact

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-3366.2` · [Guide](../guide.md) · [Design status](../../index.html)

Toggle each bit across message boundaries and compare the reconstructed value at the receiver.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.2)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3366.2 → [V-ucie-3366.2](V-ucie-3366.2.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3366.2.md) for this requirement.

## 설계 기록 · 8비트 SYNC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3366.2` → [검증 gap](V-ucie-3366.2.md)

## 판정할 조건

AoU 0.8 부록 D에서 요구하는 거래에 8비트 SYNC가 지정 위치와 값으로 들어가고 예외 거래에는 없어야 한다.

## 출처

HBF v0.7 · L3366 · HBF07.p078.b11.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`absent` · 표준 HBF 8비트 SYNC 필드를 내보내는 메시지 경로가 확인되지 않았다.

- [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

## 추적

[시험·증거·보류 사유](V-ucie-3366.2.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

## 관련 신규 조건

[UCIE-AXI](IP-UCIE-AXI.md)

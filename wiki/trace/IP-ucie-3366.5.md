# Agree on how to signal a link error

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-3366.5` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm the HBF error encoding with an independent partner before assigning any reserved value.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.5)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3366.5 → [V-ucie-3366.5](V-ucie-3366.5.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3366.5.md) for this requirement.

## 설계 기록 · Error 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3366.5` → [검증 gap](V-ucie-3366.5.md)

## 판정할 조건

규격의 프로토콜 오류를 주입하고 상대방이 Error 메시지를 정확하게 해석하여 규정된 후속 조치를 수행해야 한다.

## 출처

HBF v0.7 · L3366 · HBF07.p078.b14.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`absent` · 내부 link_error 신호만으로 상대방의 HBF Error 메시지 수신을 충족할 수 없다.

- [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)
- [rtl/link/hbf_link_core.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L193)

## 추적

[시험·증거·보류 사유](V-ucie-3366.5.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

## 관련 신규 조건

[UCIE-AOUERR](IP-UCIE-AOUERR.md)

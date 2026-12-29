# Carry all nine USER bits

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-3366.3` · [Guide](../guide.md) · [Design status](../../index.html)

Change one USER bit at a time and check it on the receiving side for every applicable message.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.3)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3366.3 → [V-ucie-3366.3](V-ucie-3366.3.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3366.3.md) for this requirement.

## 설계 기록 · 9비트 USER

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3366.3` → [검증 gap](V-ucie-3366.3.md)

## 판정할 조건

표준 상대방이 9비트 USER의 각 비트를 정확한 위치에서 수신하고 양방향으로 보존해야 한다.

## 출처

HBF v0.7 · L3366 · HBF07.p078.b12.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`partial` · 9비트 USER는 내부 FLEX에 넣는다. 표준 HBF Profile 필드에 대한 상호운용 근거가 없다.

- [rtl/link/hbf_link_core.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L126)
- [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

## 추적

[시험·증거·보류 사유](V-ucie-3366.3.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

## 관련 신규 조건

[UCIE-AXI](IP-UCIE-AXI.md)

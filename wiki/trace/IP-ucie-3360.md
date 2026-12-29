# Preserve data across host bus widths

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-ucie-3360` · [Guide](../guide.md) · [Design status](../../index.html)

Convert traffic between supported widths and compare byte positions, masks, ordering and transaction boundaries.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3360)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3360 → [V-ucie-3360](V-ucie-3360.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-ucie-3360.md) for this requirement.

## 설계 기록 · 호스트 데이터 폭 변환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3360` → [검증 gap](V-ucie-3360.md)

## 판정할 조건

512비트 외의 호스트 폭으로 연결하여 버스트 주소·길이, 데이터 및 마지막 전송을 양방향으로 보존한다.

## 출처

HBF v0.7 · L3360

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`absent` · 데이터 포트가 512비트로 고정돼 있다. 다른 폭의 호스트 변환기가 확인되지 않았다.

- [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)
- [rtl/link/hbf_link_dev.sv L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L54)

## 추적

[시험·증거·보류 사유](V-ucie-3360.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)

## 관련 신규 조건

[UCIE-FORMAT](IP-UCIE-FORMAT.md) · [UCIE-AXI](IP-UCIE-AXI.md)

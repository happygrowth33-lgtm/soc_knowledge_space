# Let firmware configure and inspect each channel

`IP-hbf-mmio` · [Guide](../guide.md) · [Design status](../../index.html)

Check register addresses, reset values, read and write permissions, reserved bits and side effects.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/mmio)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-mmio → [V-hbf-mmio](V-hbf-mmio.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## 설계 기록 · 채널 제어와 상태 레지스터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/mmio` → [검증 pass](V-hbf-mmio.md)

## 판정할 조건

전체 등록 오프셋의 초기값, 접근권한, 예약 비트, 마스크 및 쓰기 부작용을 채널별로 검증한다.

## 출처

ontology/hbf_requirements.toml:241

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 42, 65, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 106

## 구현 기준선

`full` · 레지스터 뱅크가 접근 가능 비트, 초기값과 설정 쓰기를 관리한다.

- [rtl/hbf/hbf_csr.sv L514](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L514)
- [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)
- [rtl/hbf/hbf_csr_regs.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L228)

## 추적

[시험·증거·보류 사유](V-hbf-mmio.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[BUCC](../fw/registers.md#bucc) · [TMRX](../fw/registers.md#tmrx) · [SCRATCH](../fw/registers.md#scratch)

## 관련 신규 조건

[UCIE-SBREG](IP-UCIE-SBREG.md)

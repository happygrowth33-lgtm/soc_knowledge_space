# Select a supported link speed

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`IP-hbf-grades` · [Guide](../guide.md) · [Design status](../../index.html)

Check 8, 16 and 32 GT/s and the supported combinations of one, two or four AXI ports per channel. Reject configurations the device does not advertise.

**Original review note** · Check all three speeds on the integrated link. A speed setting alone cannot confirm the physical rate.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/grades)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → IP-hbf-grades → [V-hbf-grades](V-hbf-grades.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[hbf_requirements.toml L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L28) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.29](../../raw/hbf.pdf#page=29) · [HBF 0.7.0 p.30](../../raw/hbf.pdf#page=30) · [HBF 0.7.0 p.32](../../raw/hbf.pdf#page=32) · [HBF 0.7.0 p.35](../../raw/hbf.pdf#page=35) · [HBF 0.7.0 p.54](../../raw/hbf.pdf#page=54) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.67](../../raw/hbf.pdf#page=67) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70)

Review the [subsystem test](SS-IO.md) and [Needs evidence](V-hbf-grades.md) for this requirement.

## 설계 기록 · 속도 등급과 채널별 AXI 포트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → `need/grades` → [검증 gap](V-hbf-grades.md)

## 판정할 조건

지원 형상별 AXI 1·2·4포트를 시험하고 SG1·2·3의 8·16·32 GT/s와 0.384·1.536·3.072 TB/s를 각각 확인한다.

## 출처

ontology/hbf_requirements.toml:28

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 16, 29, 30, 32, 35, 54, 55, 56

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`partial` · 포트 수와 등급 설정이 있으나 세 속도에 대응하는 전체 PHY가 통합되지 않았다.

- [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)
- [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

## 추적

[시험·증거·보류 사유](V-hbf-grades.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

## FW 레지스터

[BUCCAP](../fw/registers.md#buccap) · [VS](../fw/registers.md#vs) · [VID](../fw/registers.md#vid) · [BUCC](../fw/registers.md#bucc)

## 관련 신규 조건

[NAND-BW-04](IP-NAND-BW-04.md)

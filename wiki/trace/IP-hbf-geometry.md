# Report the actual flash layout

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`IP-hbf-geometry` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the reported die, plane, block and page counts with the address decoder. Probe the first and last addresses of each region.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/geometry)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → IP-hbf-geometry → [V-hbf-geometry](V-hbf-geometry.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[hbf_requirements.toml L235](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L235) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.22](../../raw/hbf.pdf#page=22) · [HBF 0.7.0 p.23](../../raw/hbf.pdf#page=23) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.63](../../raw/hbf.pdf#page=63) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.113](../../raw/hbf.pdf#page=113) · [HBF 0.7.0 p.114](../../raw/hbf.pdf#page=114)

Review the [subsystem test](SS-IO.md) and [Needs evidence](V-hbf-geometry.md) for this requirement.

## 설계 기록 · 다이·플레인·페이지 구성 정보

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → `need/geometry` → [검증 gap](V-hbf-geometry.md)

## 판정할 조건

지원 형상별 다이·플레인·블록·페이지 수와 용량을 실제 주소 디코딩 및 경계 주소 결과와 대조한다.

## 출처

ontology/hbf_requirements.toml:235

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 16, 22, 23, 62, 63, 112, 113, 114

## 구현 기준선

`full` · 형상 파라미터로 채널 용량과 구성 정보를 산정한다.

- [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- [rtl/hbf/hbf_csr_regs.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L105)

## 추적

[시험·증거·보류 사유](V-hbf-geometry.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

## FW 레지스터

[BUCCAP](../fw/registers.md#buccap) · [VS](../fw/registers.md#vs) · [VID](../fw/registers.md#vid) · [FIOSA](../fw/registers.md#fiosa) · [FIOSZ](../fw/registers.md#fiosz) · [GEO_R1](../fw/registers.md#geo_r1) · [GEO_R2](../fw/registers.md#geo_r2) · [GEO_R3](../fw/registers.md#geo_r3) · [GEO_R4](../fw/registers.md#geo_r4) · [GEO_R5](../fw/registers.md#geo_r5) · [ZONES](../fw/registers.md#zones) · [ZONESZ](../fw/registers.md#zonesz)

## 관련 신규 조건

[NAND-BW-04](IP-NAND-BW-04.md)

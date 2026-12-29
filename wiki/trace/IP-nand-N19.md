# Check the physical page and block layout

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`IP-nand-N19` · [Guide](../guide.md) · [Design status](../../index.html)

Match the reported page, block and plane sizes to the device and to the address decoder.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N19)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N19 → [V-nand-N19](V-nand-N19.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N19.md) for this requirement.

## 설계 기록 · 페이지·블록·플레인 형상 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N19` → [검증 gap](V-nand-N19.md)

## 판정할 조건

제품 기본 형상에서 4 KiB 페이지, 블록당 1,024페이지, 채널당 128플레인의 첫·끝 주소가 서로 별칭 없이 일치한다.

## 출처

docs/design/hbf_read.md:19 · docs/design/hbf_die.md:43

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`partial` · 현재 코어는 동작 모델이며 기존 패턴 시험은 축소 형상이다.

- [rtl/hbf/hbf_base_die.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L20)
- [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)

## 추적

[시험·증거·보류 사유](V-nand-N19.md) → [media · 별도 판정](PNR-media.md)

## FW 레지스터

[FIOSA](../fw/registers.md#fiosa) · [FIOSZ](../fw/registers.md#fiosz) · [GEO_R1](../fw/registers.md#geo_r1) · [GEO_R2](../fw/registers.md#geo_r2) · [GEO_R3](../fw/registers.md#geo_r3) · [GEO_R4](../fw/registers.md#geo_r4) · [GEO_R5](../fw/registers.md#geo_r5) · [ZONES](../fw/registers.md#zones) · [ZONESZ](../fw/registers.md#zonesz)

## 관련 신규 조건

[NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-ONFI-01](IP-NAND-ONFI-01.md) · [NAND-ECC-01](IP-NAND-ECC-01.md)

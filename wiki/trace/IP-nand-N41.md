# Publish the retention limit after power loss

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`IP-nand-N41` · [Guide](../guide.md) · [Design status](../../index.html)

Document the tested storage time and temperature the device can tolerate without power.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N41)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N41 → [V-nand-N41](V-nand-N41.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N41.md) for this requirement.

## 설계 기록 · 전원 차단 후 보존 한계 고지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N41` → [검증 gap](V-nand-N41.md)

## 판정할 조건

전원 차단 보장 시간이 명확해야 하며 보장 밖에서 검증되지 않은 이전 내용을 정상 사용하지 않는다.

## 출처

HBF07.p106.b01.s05 · HBF07.p106.b01.s06

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 구현 기준선

`partial` · 전원 인가 24시간을 전원 차단 보장으로 사용하지 않는다.

- [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

## 추적

[시험·증거·보류 사유](V-nand-N41.md) → [media · 별도 판정](PNR-media.md)

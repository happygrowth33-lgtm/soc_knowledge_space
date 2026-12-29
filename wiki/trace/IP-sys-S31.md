# Resolve pending DMA transfers after link loss

**Micro Architecture Planning** · [MA-DMA · Channel DMA recovery](../microarchitecture/MA-DMA.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md)

`IP-sys-S31` · [Guide](../guide.md) · [Design status](../../index.html)

Drop the link partway through a transfer and check that firmware can tell which data was committed.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S31)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S31 → [V-sys-S31](V-sys-S31.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S31.md) for this requirement.

## 설계 기록 · 미완료 DMA와 링크 단절의 원자성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S31` → [검증 gap](V-sys-S31.md)

## 판정할 조건

HBM에서 NAND로 복사하는 도중 링크 손실이 발생해도 요청이 한 번만 완료되거나 명시적으로 실패한다. 부분 페이지가 정상으로 공개되지 않는다.

## 출처

docs/design/soc.md:265 · HBF07.p082.b01.s01 · HBF07.p082.b01.s02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 82

## 구현 기준선

`partial` · 단일 경로 회복과 전체 패키지 동시 장애를 구분해야 한다.

- [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

## 추적

[시험·증거·보류 사유](V-sys-S31.md) → [system · 별도 판정](PNR-system.md)

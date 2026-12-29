# Sustain 3.072 TB/s from one HBF stack

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`IP-hbf-rate` · [Guide](../guide.md) · [Design status](../../index.html)

At speed grade 3, all 16 channels must deliver at least 192 GB/s each. Measure them over the same interval and count each completed byte once.

**Original review note** · The adapter moved raw data at the target rate. We still need to measure useful reads on all 16 channels at once.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/rate)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → IP-hbf-rate → [V-hbf-rate](V-hbf-rate.md)

Physical design · [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · [system](PNR-system.md)

## Source and acceptance

[hbf_requirements.toml L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L22) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Review the [subsystem test](SS-IO.md) and [Needs evidence](V-hbf-rate.md) for this requirement.

## 설계 기록 · 스택당 3.072 TB/s 읽기 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → `need/rate` → [검증 gap](V-hbf-rate.md)

## 판정할 조건

SG3에서 16채널을 동시에 읽어 채널별 유효 대역폭 192 GB/s 이상, 스택 합계 3.072 TB/s 이상을 같은 계측 창에서 충족한다.

## 출처

ontology/hbf_requirements.toml:22

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 16

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`full` · 16채널 읽기 경로와 포트별 512비트 응답 경로가 있다. 전 채널에서의 지속 속도는 별도 계측 대상이다.

- [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- [rtl/hbf/hbf_rd_core.sv L294](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_core.sv#L294)
- [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

## 추적

[시험·증거·보류 사유](V-hbf-rate.md) → [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md)

## 관련 신규 조건

[NAND-REF-04](IP-NAND-REF-04.md) · [NAND-BW-01](IP-NAND-BW-01.md) · [NAND-BW-03](IP-NAND-BW-03.md)

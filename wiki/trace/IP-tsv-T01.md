# Preserve bit order through the stack

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-tsv-T01` · [Guide](../guide.md) · [Design status](../../index.html)

Send known patterns in both directions and compare every bit at the receiving die.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T01)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T01 → [V-tsv-T01](V-tsv-T01.md)

Physical design · [hbf_die_pins](PNR-hbf_die_pins.md) · [hbf_cmd](PNR-hbf_cmd.md) · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L75) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Review the [subsystem test](SS-TSV.md) and [Passed](V-tsv-T01.md) for this requirement.

## 설계 기록 · 양방향 데이터와 비트 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T01` → [검증 pass](V-tsv-T01.md)

## 판정할 조건

4단 디지털 체인에서 두 코어 경로의 송수신 1,152비트와 플레인·beat 태그가 정확한 방향과 순서로 전달된다.

## 출처

HBF07.p018.b04.s01 · docs/design/hbf_die.md:75

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 18

## 구현 기준선

`full` · 기본 폭 디지털 체인 양단을 시험했다. 물리 접속의 도통은 별도다.

- [rtl/hbf/hbf_die_chain.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L75)
- [rtl/hbf/hbf_die_chain.sv L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L87)
- [rtl/hbf/hbf_die_pins.sv L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L66)
- [rtl/hbf/hbf_die_pins.sv L74](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L74)

## 추적

[시험·증거·보류 사유](V-tsv-T01.md) → [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)

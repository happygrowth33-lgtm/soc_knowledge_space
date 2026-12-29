# Reset one path without disturbing another

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md)

`IP-tsv-T03` · [Guide](../guide.md) · [Design status](../../index.html)

Reset each interface independently and verify that unrelated planes keep their state.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T03)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T03 → [V-tsv-T03](V-tsv-T03.md)

Physical design · [hbf_die_pins](PNR-hbf_die_pins.md) · [hbf_cmd](PNR-hbf_cmd.md) · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Review the [subsystem test](SS-TSV.md) and [Passed](V-tsv-T03.md) for this requirement.

## 설계 기록 · 경로별 리셋과 플레인 상태 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T03` → [검증 pass](V-tsv-T03.md)

## 판정할 조건

코어 경로 0 리셋 중 해당 valid와 idle은 비활성이고 경로 1의 명령·플레인 상태·데이터에 오류가 없어야 한다.

## 출처

HBF07.p018.b04.s01 · docs/design/hbf_die.md:76

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 18

## 구현 기준선

`full` · 디지털 블록의 같은 주파수 조건이다. 리셋 도메인 물리 검증은 남아 있다.

- [rtl/hbf/hbf_die_chain.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L94)
- [rtl/hbf/hbf_die_chain.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L97)
- [rtl/hbf/hbf_die_pins.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L64)

## 추적

[시험·증거·보류 사유](V-tsv-T03.md) → [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)

# Keep a stalled command intact

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md)

`IP-tsv-T02` · [Guide](../guide.md) · [Design status](../../index.html)

Hold each request through a stall and verify that it reaches the selected die exactly once.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T02)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T02 → [V-tsv-T02](V-tsv-T02.md)

Physical design · [hbf_die_pins](PNR-hbf_die_pins.md) · [hbf_cmd](PNR-hbf_cmd.md) · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Review the [subsystem test](SS-TSV.md) and [Passed](V-tsv-T02.md) for this requirement.

## 설계 기록 · 정체 중 명령 무손실 전달

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T02` → [검증 pass](V-tsv-T02.md)

## 판정할 조건

각 코어 경로의 ready가 따로 정지해도 수락된 명령의 값·순서가 유지되며 해제 후 누락·중복이 없어야 한다.

## 출처

HBF07.p018.b04.s01 · docs/design/hbf_die.md:92

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 18

## 구현 기준선

`full` · 단일 채널 안의 두 독립 명령 FIFO 경로를 확인했다.

- [rtl/hbf/hbf_die_chain.sv L103](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L103)
- [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)

## 추적

[시험·증거·보류 사유](V-tsv-T02.md) → [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)

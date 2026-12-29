# Route commands to the correct core channel

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md)

`IP-nand-N01` · [Guide](../guide.md) · [Design status](../../index.html)

Use the low plane bit to select the channel. Preserve the row, read level and command fields.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N01)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N01 → [V-nand-N01](V-nand-N01.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L82) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N01.md) for this requirement.

## 설계 기록 · 두 코어 채널의 명령 분배

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N01` → [검증 pass](V-nand-N01.md)

## 판정할 조건

플레인 번호의 최하위 비트와 코어 채널이 일치하고 물리 행·레벨·명령 필드의 누락과 변조가 없어야 한다.

## 출처

HBF07.p019.b05.s01 · docs/design/hbf_die.md:82

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 룩업 결과를 원 요청에 결합한다. 0·4·8단 레지스터 구성에서 점검했다.

- [rtl/hbf/hbf_cmd.sv L145](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L145)
- [rtl/hbf/hbf_cmd.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L162)
- [rtl/hbf/hbf_cmd.sv L227](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L227)

## 추적

[시험·증거·보류 사유](V-nand-N01.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-REF-05](IP-NAND-REF-05.md)

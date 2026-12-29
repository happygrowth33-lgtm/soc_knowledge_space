# Return each sensing result once

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md)

`IP-nand-N06` · [Guide](../guide.md) · [Design status](../../index.html)

Hold a completed result while the receiver is busy. Deliver it once when the receiver resumes.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N06)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N06 → [V-nand-N06](V-nand-N06.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L88) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N06.md) for this requirement.

## 설계 기록 · 센스 보고 역압과 중복 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N06` → [검증 pass](V-nand-N06.md)

## 판정할 조건

SENSE 한 번마다 해당 물리 블록 보고가 한 번 나가며 수신 정체가 풀리면 대기 요청을 빠짐없이 처리한다.

## 출처

docs/design/hbf_die.md:88 · HBF07.p019.b13.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 보고가 남아 있으면 다음 SENSE의 전송을 보류한다.

- [rtl/hbf/hbf_cmd.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L183)
- [rtl/hbf/hbf_cmd.sv L194](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L194)

## 추적

[시험·증거·보류 사유](V-nand-N06.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-BW-02](IP-NAND-BW-02.md)

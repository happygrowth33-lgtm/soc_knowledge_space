# Issue commands at the promised rate

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`IP-nand-N03` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the gap between accepted commands when the target is ready throughout the run.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N03)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N03 → [V-nand-N03](V-nand-N03.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L87) · [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N03.md) for this requirement.

## 설계 기록 · 무정체 명령 발행 간격

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N03` → [검증 pass](V-nand-N03.md)

## 판정할 조건

명령 경계에서 SENSE·DROP 지연은 3+MR_LAT, 소거는 2사이클이다. 독립 플레인은 코어 채널당 매 사이클 한 명령이 나와야 한다.

## 출처

docs/design/hbf_die.md:87 · docs/design/hbf_die.md:92

## 구현 기준선

`full` · 코어 명령 모듈에서의 지연이다. 물리 배선 및 어레이 시간은 별도다.

- [rtl/hbf/hbf_cmd.sv L137](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L137)
- [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185)

## 추적

[시험·증거·보류 사유](V-nand-N03.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-BW-02](IP-NAND-BW-02.md)

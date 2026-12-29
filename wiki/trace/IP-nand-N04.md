# Make progress on writes and erases

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md)

`IP-nand-N04` · [Guide](../guide.md) · [Design status](../../index.html)

A continuous stream of reads must still leave opportunities to program and erase blocks.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N04)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N04 → [V-nand-N04](V-nand-N04.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N04.md) for this requirement.

## 설계 기록 · 쓰기·소거 기아 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N04` → [검증 pass](V-nand-N04.md)

## 판정할 조건

읽기를 우선하되 대기 중인 프로그램·소거를 추월하는 읽기 횟수가 중재기 설정 한도를 넘지 않아야 한다.

## 출처

docs/design/hbf_die.md:92 · HBF07.p019.b09.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · W_WAIT 기본값은 16이다. 핀의 강제 정체 시간을 응답 상한으로 해석하지 않는다.

- [rtl/hbf/hbf_cmd.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L26)
- [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185)
- [rtl/hbf/hbf_cmd.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L196)

## 추적

[시험·증거·보류 사유](V-nand-N04.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

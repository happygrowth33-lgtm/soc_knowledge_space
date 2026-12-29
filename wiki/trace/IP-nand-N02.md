# Hold the command steady while stalled

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-nand-N02` · [Guide](../guide.md) · [Design status](../../index.html)

Keep the command and its payload unchanged until the receiving side accepts it.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N02)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N02 → [V-nand-N02](V-nand-N02.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N02.md) for this requirement.

## 설계 기록 · 명령 정체 중 페이로드 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N02` → [검증 pass](V-nand-N02.md)

## 판정할 조건

valid가 올라간 뒤 ready까지 명령이 고정되며 수락한 명령은 한 번씩만 핀에 도착해야 한다.

## 출처

docs/design/hbf_die.md:92 · HBF07.p019.b09.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 출력 갱신은 비어 있거나 상대가 수락할 때만 허용한다.

- [rtl/hbf/hbf_cmd.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L182)
- [rtl/hbf/hbf_cmd.sv L199](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L199)

## 추적

[시험·증거·보류 사유](V-nand-N02.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

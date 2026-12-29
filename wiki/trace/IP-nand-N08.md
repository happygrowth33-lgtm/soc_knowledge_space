# Resume work after the core resets

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`IP-nand-N08` · [Guide](../guide.md) · [Design status](../../index.html)

Clear stale work, restore ownership and verify the first new command completes correctly.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N08)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N08 → [V-nand-N08](V-nand-N08.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [media](PNR-media.md)

## Source and acceptance

[hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N08.md) for this requirement.

## 설계 기록 · 코어 리셋 후 명령 진행 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N08` → [검증 pass](V-nand-N08.md)

## 판정할 조건

리셋이 진행 중인 연산을 취소한 뒤 대기 플레인이 영구히 busy로 남지 않아야 한다.

## 출처

docs/design/hbf_die.md:76

## 구현 기준선

`full` · OP_RESET의 대상이 되는 플레인의 가드가 해제된다.

- [rtl/hbf/hbf_cmd.sv L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L247)
- [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

## 추적

[시험·증거·보류 사유](V-nand-N08.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-ONFI-04](IP-NAND-ONFI-04.md)

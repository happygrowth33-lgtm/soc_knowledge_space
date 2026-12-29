# Prevent a second command from claiming a busy plane

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`IP-nand-N05` · [Guide](../guide.md) · [Design status](../../index.html)

Cover the delay between issuing a command and seeing its busy flag. Only one owner may use the plane.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N05)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N05 → [V-nand-N05](V-nand-N05.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N05.md) for this requirement.

## 설계 기록 · 플레인 busy 반영 공백 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N05` → [검증 pass](V-nand-N05.md)

## 판정할 조건

어레이 명령 수락 직후부터 코어의 busy 응답이 도착할 때까지 같은 플레인을 다시 할당하지 않는다.

## 출처

docs/design/hbf_die.md:92

## 구현 기준선

`full` · 가드 비트가 왕복 지연 사이의 재할당을 막는다.

- [rtl/hbf/hbf_cmd.sv L244](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L244)
- [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

## 추적

[시험·증거·보류 사유](V-nand-N05.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-BW-02](IP-NAND-BW-02.md)

# Start each NAND die in the right order

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-nand-N10` · [Guide](../guide.md) · [Design status](../../index.html)

Check the reset and initialization sequence for every die before the first data access.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N10)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N10 → [V-nand-N10](V-nand-N10.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N10.md) for this requirement.

## 설계 기록 · NAND 전원 인가 초기화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N10` → [검증 pass](V-nand-N10.md)

## 판정할 조건

부팅 제어기가 코어 RESET과 초기화 절차를 거쳐 정상 구동으로 전환하며 이전 대기 명령이 복구를 막지 않아야 한다.

## 출처

HBF07.p019.b11.s01 · docs/design/hbf_die.md:77

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 단일 채널의 부팅 제어기 판정이다. 전체 링크 기동은 own.1이 별도로 차단한다.

- [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390)
- [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

## 추적

[시험·증거·보류 사유](V-nand-N10.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

## 관련 신규 조건

[NAND-ONFI-01](IP-NAND-ONFI-01.md)

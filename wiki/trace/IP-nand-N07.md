# Hand control from startup to normal operation

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`IP-nand-N07` · [Guide](../guide.md) · [Design status](../../index.html)

Let the boot engine finish its last command before the normal scheduler takes over.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N07)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N07 → [V-nand-N07](V-nand-N07.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_die.md L86](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L86)

Review the [subsystem test](SS-CMD.md) and [Passed](V-nand-N07.md) for this requirement.

## 설계 기록 · 부팅 엔진과 일반 경로 소유권 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N07` → [검증 pass](V-nand-N07.md)

## 판정할 조건

유휴 경계에서 소유권이 바뀌면 부팅 전용 모드에서는 일반 읽기·쓰기를 수락하지 않고 데이터 소스가 뒤섞이지 않아야 한다.

## 출처

docs/design/hbf_die.md:86

## 구현 기준선

`full` · own이 수락과 데이터 선택을 제어한다.

- [rtl/hbf/hbf_cmd.sv L143](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L143)
- [rtl/hbf/hbf_cmd.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L170)
- [rtl/hbf/hbf_cmd.sv L213](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L213)

## 추적

[시험·증거·보류 사유](V-nand-N07.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_boot · accepted](PNR-hbf_boot.md)

# Isolate a failed stack

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`IP-sys-S34` · [Guide](../guide.md) · [Design status](../../index.html)

Take one stack offline, report its state and measure which operations can still run on the remaining stacks.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S34)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S34 → [V-sys-S34](V-sys-S34.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S34.md) for this requirement.

## 설계 기록 · 한 스택의 장애 격리와 부분 운전

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S34` → [검증 gap](V-sys-S34.md)

## 판정할 조건

한 스택을 격리했을 때 정상 스택의 무관한 요청은 완료되고 손실된 주소에 대한 요청은 명시된 복구 또는 실패 경로를 따른다.

## 출처

docs/design/soc.md:265 · docs/design/hbf_die.md:12

## 구현 기준선

`partial` · 제품의 축소 운전 허용 범위와 최대 복구 시간을 먼저 정해야 한다.

- [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)

## 추적

[시험·증거·보류 사유](V-sys-S34.md) → [system · 별도 판정](PNR-system.md)

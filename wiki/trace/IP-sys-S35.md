# Carry errors back from all 64 channels

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`IP-sys-S35` · [Guide](../guide.md) · [Design status](../../index.html)

Inject a fault on each channel and verify that the host receives the right source, address and status.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S35)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S35 → [V-sys-S35](V-sys-S35.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L346](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L346) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S35.md) for this requirement.

## 설계 기록 · 64개 채널 전체의 데이터 오류 전파

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S35` → [검증 gap](V-sys-S35.md)

## 판정할 조건

각 채널에서 복구 불가 페이지를 주입하면 정확한 스택·채널·주소가 기록되고 잘못된 추론 결과가 성공으로 공개되지 않는다.

## 출처

docs/design/soc.md:346 · docs/design/hbf_die.md:12

## 구현 기준선

`partial` · 정상 통합 실행과 일부 결함 주입만으로 전 채널 오류 전파는 판정할 수 없다.

- [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)
- [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

## 추적

[시험·증거·보류 사유](V-sys-S35.md) → [system · 별도 판정](PNR-system.md)

# Avoid idle cycles between expert layers

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`IP-npu-R14` · [Guide](../guide.md) · [Design status](../../index.html)

When the next layer record arrives 8.5 µs early, the controller must keep the expert engines running without a gap.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R14)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R14 → [V-npu-R14](V-npu-R14.md)

Physical design · [software](PNR-software.md)

## Source and acceptance

[soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R14.md) for this requirement.

## 설계 기록 · 전문가 엔진의 제어 대기 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R14` → [검증 gap](V-npu-R14.md)

## 판정할 조건

레이어 레코드가 8.5 µs 먼저 도착하면 레이어 경계 제어 유휴가 0사이클이고 지연 도착 시 오동작 없이 기다린다.

## 출처

docs/design/soc.md:32

## 구현 기준선

`full` · 레이어 레코드 FIFO 및 발행 조건으로 다음 레이어를 대기시킨다.

- [rtl/soc/eng_adapter_rec.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L119)
- [rtl/soc/eng_adapter_rec.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L153)
- [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)

## 추적

[시험·증거·보류 사유](V-npu-R14.md) → [software · 별도 판정](PNR-software.md)

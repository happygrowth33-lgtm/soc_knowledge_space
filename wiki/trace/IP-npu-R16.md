# Give the control CPU enough time to issue work

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`IP-npu-R16` · [Guide](../guide.md) · [Design status](../../index.html)

At a 2 ns clock, each record must take at most 150 cycles to send. CPU utilization must stay at or below 50% over the same interval.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R16)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R16 → [V-npu-R16](V-npu-R16.md)

Physical design · [software](PNR-software.md)

## Source and acceptance

[soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R16.md) for this requirement.

## 설계 기록 · 제어 CPU의 발행 시간과 점유율

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R16` → [검증 gap](V-npu-R16.md)

## 판정할 조건

2 ns 클록에서 레코드별 전송 최댓값 ≤150사이클, 같은 작업 구간의 컨트롤러 점유율 ≤50%를 함께 측정한다.

## 출처

docs/design/soc.md:33

## 구현 기준선

`full` · 제어 CPU와 펌웨어가 여유 공간을 확인한 뒤 패킷으로 레코드를 발행한다.

- [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- [sw/ctl/play.c L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L33)
- [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)

## 추적

[시험·증거·보류 사유](V-npu-R16.md) → [software · 별도 판정](PNR-software.md)

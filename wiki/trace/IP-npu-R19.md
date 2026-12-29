# Replay a step after losing a flash page

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`IP-npu-R19` · [Guide](../guide.md) · [Design status](../../index.html)

Log the lost page, recover the data and replay the step. Compare the output bit for bit with the original run.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R19)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R19 → [V-npu-R19](V-npu-R19.md)

Physical design · [npu_rd_lane](PNR-npu_rd_lane.md) · [software](PNR-software.md)

## Source and acceptance

[soc.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L36)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R19.md) for this requirement.

## 설계 기록 · 플래시 페이지 유실 기록과 스텝 재실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R19` → [검증 gap](V-npu-R19.md)

## 판정할 조건

페이지 유실을 주입해 스택·채널·레인·페이지가 모두 기록되고 스텝 재실행 후 최종 출력이 정상 실행과 비트 단위로 일치하는지 본다.

## 출처

docs/design/soc.md:36

## 구현 기준선

`partial` · 페이지 오류 처리와 재실행 루프는 확인했다. 모든 로그 필드의 종단 연결은 미확인이다.

- [rtl/hbf_rd_lane_ctl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_rd_lane_ctl.sv#L1)
- [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)
- [sw/ctl/play.c L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L281)

## 추적

[시험·증거·보류 사유](V-npu-R19.md) → [npu_rd_lane · clock tree](PNR-npu_rd_lane.md) / [software · 별도 판정](PNR-software.md)

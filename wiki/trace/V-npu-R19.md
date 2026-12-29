# Replay a step after losing a flash page

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`V-npu-R19` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Log the lost page, recover the data and replay the step. Compare the output bit for bit with the original run.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R19)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R19](IP-npu-R19.md) → V-npu-R19

## Source and evidence

[soc.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L36)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[npu_rd_lane](PNR-npu_rd_lane.md) · Clock tree<br>[software](PNR-software.md) · Separate scope

## 설계 기록 · 플래시 페이지 유실 기록과 스텝 재실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R19](IP-npu-R19.md) → V-npu-R19

**검증 기준선 · gap**

링크 단절 시험만으로 페이지 유실 시의 스택·채널·레인·페이지 로그와 재실행 후 비트 일치를 보장할 수 없습니다.

페이지 유실을 주입해 스택·채널·레인·페이지가 모두 기록되고 스텝 재실행 후 최종 출력이 정상 실행과 비트 단위로 일치하는지 본다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[npu_rd_lane · clock tree](PNR-npu_rd_lane.md) / [software · 별도 판정](PNR-software.md)

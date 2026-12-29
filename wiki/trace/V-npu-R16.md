# Give the control CPU enough time to issue work

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`V-npu-R16` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

At a 2 ns clock, each record must take at most 150 cycles to send. CPU utilization must stay at or below 50% over the same interval.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R16)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R16](IP-npu-R16.md) → V-npu-R16

## Source and evidence

[soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[software](PNR-software.md) · Separate scope

## 설계 기록 · 제어 CPU의 발행 시간과 점유율

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R16](IP-npu-R16.md) → V-npu-R16

**검증 기준선 · gap**

두 CPU의 명령·응답을 확인했습니다. 2 ns 기준 레코드당 150사이클 이하와 CPU 점유율 50% 이하를 측정해야 합니다.

2 ns 클록에서 레코드별 전송 최댓값 ≤150사이클, 같은 작업 구간의 컨트롤러 점유율 ≤50%를 함께 측정한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[software · 별도 판정](PNR-software.md)

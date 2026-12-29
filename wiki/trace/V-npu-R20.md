# Stay inside the die area and routing budgets

**Micro Architecture Planning** · [MA-AREA · Floorplan envelopes](../microarchitecture/MA-AREA.md)

`V-npu-R20` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

On each 33 × 26 mm die, allow up to 60 mm² for added cells and RAM. Check each route against the 60% track-use limit.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R20)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R20](IP-npu-R20.md) → V-npu-R20

## Source and evidence

[soc.md L37](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L37)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 다이 면적과 배선 사용률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R20](IP-npu-R20.md) → V-npu-R20

**검증 기준선 · gap**

추정과 개별 블록 자료입니다. 완성 다이에서 추가 셀·RAM과 채널별 배선 사용량을 검증해야 합니다.

33 × 26 mm의 각 다이에서 추가 셀과 RAM ≤60 mm², 모든 채널과 타일 상부의 경로별 트랙 사용률 ≤60%를 최종 도면과 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

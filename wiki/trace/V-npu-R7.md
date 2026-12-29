# Run short and long requests together

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md)

`V-npu-R7` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Mix 8K and 114K contexts in the same scheduling table and measure the cost of alignment and scheduling.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R7)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R7](IP-npu-R7.md) → V-npu-R7

## Source and evidence

[soc.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L27)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[model](PNR-model.md) · Separate scope

## 설계 기록 · 길이가 다른 요청의 동시 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R7](IP-npu-R7.md) → V-npu-R7

**검증 기준선 · gap**

혼합 길이의 모델 결과입니다. 같은 테이블을 유지한 RTL 실행과 시간 비교가 필요합니다.

반 다이별 64항목 표를 고정한 채 8K·114K를 절반씩 처리한다. 정렬 시 평균과의 허용차 및 비정렬 시 19% 추가 비용의 판정 기준을 확정하고 측정한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[model · 별도 판정](PNR-model.md)

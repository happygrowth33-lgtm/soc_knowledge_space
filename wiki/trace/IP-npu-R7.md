# Run short and long requests together

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md)

`IP-npu-R7` · [Guide](../guide.md) · [Design status](../../index.html)

Mix 8K and 114K contexts in the same scheduling table and measure the cost of alignment and scheduling.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R7)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R7 → [V-npu-R7](V-npu-R7.md)

Physical design · [model](PNR-model.md)

## Source and acceptance

[soc.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L27)

Review the [subsystem test](SS-EXEC.md) and [Needs evidence](V-npu-R7.md) for this requirement.

## 설계 기록 · 길이가 다른 요청의 동시 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R7` → [검증 gap](V-npu-R7.md)

## 판정할 조건

반 다이별 64항목 표를 고정한 채 8K·114K를 절반씩 처리한다. 정렬 시 평균과의 허용차 및 비정렬 시 19% 추가 비용의 판정 기준을 확정하고 측정한다.

## 출처

docs/design/soc.md:27

## 구현 기준선

`partial` · 혼합 부하 계산과 테이블 생성기는 있다. 64항목 길이 표의 전체 RTL 동작과 허용 오차는 미확정이다.

- [studies/soc_arch/mixed.py L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/mixed.py#L9)
- [tools/soc/mktable.py L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/mktable.py#L1)

## 추적

[시험·증거·보류 사유](V-npu-R7.md) → [model · 별도 판정](PNR-model.md)

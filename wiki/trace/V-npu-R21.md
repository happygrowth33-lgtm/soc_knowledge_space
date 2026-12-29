# Run flash maintenance in the background

**Micro Architecture Planning** · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-npu-R21` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure rewrite rates at full and thermally limited speeds while keeping the expert bandwidth loss at or below 1%.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R21)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R21](IP-npu-R21.md) → V-npu-R21

## Source and evidence

[soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[software](PNR-software.md) · Separate scope

## 설계 기록 · 백그라운드 플래시 관리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R21](IP-npu-R21.md) → V-npu-R21

**검증 기준선 · gap**

모델·열 조건별 재기록 대역폭과 R1 대비 성능 저하 1% 이내를 동시에 측정해야 합니다.

M4·V4.1의 스택당 재기록률이 최고 속도에서 각각 ≥5.7·4.6 GB/s, 열 제한에서 ≥1.2·1.0 GB/s이며 R1 성능 하락이 1% 이하여야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[software · 별도 판정](PNR-software.md)

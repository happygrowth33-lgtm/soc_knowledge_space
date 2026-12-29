# Keep model outputs on the chip

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md)

`V-npu-R22` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the 64 B host command format and ensure that logits stay on the chip during normal work, failures and retries.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R22)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R22](IP-npu-R22.md) → V-npu-R22

## Source and evidence

[soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[software](PNR-software.md) · Separate scope

## 설계 기록 · 호스트 명령 크기와 로짓 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R22](IP-npu-R22.md) → V-npu-R22

**검증 기준선 · gap**

64 B 명령 형식과 로짓이 칩 밖으로 나가지 않는다는 속성을 각각 증명해야 합니다.

호스트 명령은 정확히 64 B이고 정상·오류·재시도에서 로짓 데이터가 칩 외부 인터페이스에 나타나지 않아야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[software · 별도 판정](PNR-software.md)

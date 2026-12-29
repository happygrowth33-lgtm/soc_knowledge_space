# Keep model outputs on the chip

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md)

`IP-npu-R22` · [Guide](../guide.md) · [Design status](../../index.html)

Check the 64 B host command format and ensure that logits stay on the chip during normal work, failures and retries.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R22)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R22 → [V-npu-R22](V-npu-R22.md)

Physical design · [software](PNR-software.md)

## Source and acceptance

[soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R22.md) for this requirement.

## 설계 기록 · 호스트 명령 크기와 로짓 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R22` → [검증 gap](V-npu-R22.md)

## 판정할 조건

호스트 명령은 정확히 64 B이고 정상·오류·재시도에서 로짓 데이터가 칩 외부 인터페이스에 나타나지 않아야 한다.

## 출처

docs/design/soc.md:38

## 구현 기준선

`partial` · 테스트용 메일박스와 명령 설계는 있다. 실제 호스트 링크 및 로짓 차단에 대한 종단 확인이 남았다.

- [docs/design/soc.md L269](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md#L269)
- [sw/ctl/box.h L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/box.h#L25)
- [sw/ctl/main.c L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/main.c#L1)

## 추적

[시험·증거·보류 사유](V-npu-R22.md) → [software · 별도 판정](PNR-software.md)

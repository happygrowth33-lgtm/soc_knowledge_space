# Meet the synthesis clock targets

**Micro Architecture Planning** · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`V-npu-R18` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check each required block at 1.15 GHz or above and the controller at 500 MHz or above under typical pre-route conditions.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R18)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R18](IP-npu-R18.md) → V-npu-R18

## Source and evidence

[soc.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L35)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[attn_tile](PNR-attn_tile.md) · Wires drawn<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 합성 후 블록·컨트롤러 주파수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R18](IP-npu-R18.md) → V-npu-R18

**검증 기준선 · gap**

일부 블록 자료입니다. TT 무배선 합성 1.15 GHz와 제어 CPU 500 MHz 기준으로 전수 대조해야 합니다.

전 대상 블록의 배선 제외 TT 합성 결과가 각각 ≥1.15 GHz, 제어기는 ≥500 MHz여야 한다. 누락된 블록이 있으면 보류한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[attn_tile · wires drawn](PNR-attn_tile.md) / [system · 별도 판정](PNR-system.md)

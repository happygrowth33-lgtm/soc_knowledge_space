# Allow for clock skew between tiles

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`IP-npu-R17` · [Guide](../guide.md) · [Design status](../../index.html)

Transfer data without errors across phase shifts of 1,152 to 1,760 ps. Check that the test can detect a violation outside the range.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R17)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R17 → [V-npu-R17](V-npu-R17.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L34)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R17.md) for this requirement.

## 설계 기록 · 타일 간 클록 위상 여유

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R17` → [검증 gap](V-npu-R17.md)

## 판정할 조건

위상 이동 1152~1760 ps에서 데이터 오류가 없어야 하고, 허용 범위 밖에서 벤치가 오류를 검출해야 한다.

## 출처

docs/design/soc.md:34

## 구현 기준선

`full` · 인접 링크의 전달 클록과 비동기 경계의 동기화 회로가 있다.

- [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83)
- [rtl/soc/ss_port.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ss_port.sv#L123)

## 추적

[시험·증거·보류 사유](V-npu-R17.md) → [system · 별도 판정](PNR-system.md)

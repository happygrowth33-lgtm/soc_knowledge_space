# Allow for clock skew between tiles

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`V-npu-R17` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Transfer data without errors across phase shifts of 1,152 to 1,760 ps. Check that the test can detect a violation outside the range.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R17)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R17](IP-npu-R17.md) → V-npu-R17

## Source and evidence

[soc.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L34)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 타일 간 클록 위상 여유

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R17](IP-npu-R17.md) → V-npu-R17

**검증 기준선 · gap**

위상 예산 계산입니다. 경계 안에서 무오류, 경계 밖에서 시험이 오류를 잡는지 검증해야 합니다.

위상 이동 1152~1760 ps에서 데이터 오류가 없어야 하고, 허용 범위 밖에서 벤치가 오류를 검출해야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

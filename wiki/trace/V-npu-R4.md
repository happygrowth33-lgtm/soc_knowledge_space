# Support the required expert shapes

**Micro Architecture Planning** · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md)

`V-npu-R4` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Sweep expert count, activation width and token count. Reject a configuration that exceeds the 75.5 Mbit budget.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R4)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R4](IP-npu-R4.md) → V-npu-R4

## Source and evidence

[soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 전문가 형상·선택 수·활성값 폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R4](IP-npu-R4.md) → V-npu-R4

**검증 기준선 · gap**

축소 테이블 두 종류만 확인했습니다. 8비트 경로, 최대 형상 및 한계 초과 거부를 따로 검증해야 합니다.

입력 8192에서 4비트 2048토큰·8비트 1024토큰, 선택 32, 전문가 2048 및 2종 형상을 시험한다. 75.5 Mbit 초과는 거부한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md)

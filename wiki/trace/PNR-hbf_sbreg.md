# Channel register access

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`PNR-hbf_sbreg` · [Guide](../guide.md) · [Design status](../../index.html)

Reach the channel registers through the sideband link.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_sbreg)

## 설계 기록 · hbf_sbreg

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

registers of a channel through the sideband of the link

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_sbreg_asap7_900_cg | 6,861 |  | 1,626 / 1,099 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L47) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/sideband](IP-hbf-sideband.md) | UCIe 사이드밴드 레지스터 접근 | partial | [gap](V-hbf-sideband.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [UCIE-SBREG](IP-UCIE-SBREG.md) | 사이드밴드 레지스터 요청 | unassessed | [시험 예정](V-UCIE-SBREG.md) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | 데이터 유무별 사이드밴드 메시지 | unassessed | [시험 예정](V-UCIE-SBMSG.md) |

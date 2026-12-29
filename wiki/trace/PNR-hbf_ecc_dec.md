# Error correction decoder

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`PNR-hbf_ecc_dec` · [Guide](../guide.md) · [Design status](../../index.html)

Correct up to six bad cells in each group of 576.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_ecc_dec)

## 설계 기록 · hbf_ecc_dec

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

decoder, repairs 6 wrong cells in 576

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2 | 83,780 |  | 1,039 / 690 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/ecc](IP-hbf-ecc.md) | 오류 정정과 비트 손실률 | full | [blocked](V-hbf-ecc.md) |
| [nand/N28](IP-nand-N28.md) | 코드워드의 오류 정정 경계 | full | [pass](V-nand-N28.md) |
| [nand/N31](IP-nand-N31.md) | 고정정 워드 경고와 데이터 유효성 | full | [pass](V-nand-N31.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | BCH 저장 공간 경계 | unassessed | [시험 예정](V-NAND-ECC-01.md) |
| [NAND-ECC-02](IP-NAND-ECC-02.md) | BCH와 LDPC 선택 평가 | unassessed | [조건부](V-NAND-ECC-02.md) |

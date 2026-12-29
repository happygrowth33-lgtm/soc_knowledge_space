# Compare BCH and LDPC on the same errors

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`V-NAND-ECC-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure the remaining error rate, read overhead, area, energy and latency on identical error traces before choosing a code.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/NAND-ECC-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [IP-NAND-ECC-02](IP-NAND-ECC-02.md) → V-NAND-ECC-02

## Source and evidence

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [Read recovery](SS-MARGIN.md)

### Physical targets

[hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned

## 설계 기록 · BCH와 LDPC 선택 평가

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [NAND-ECC-02](IP-NAND-ECC-02.md) → V-NAND-ECC-02

**신규 검증 · 조건부**

LDPC는 선택 후보이며 구현 근거가 없다.

## 시험과 합격 기준

동일한 오류 추적을 두 경로에 넣어 정정·미정정·오정정 수, 지연 분위수와 저장량을 기록한다. 목표 오류율과 신뢰수준 확정 전 채택을 보류한다.

## 기존 시험을 조사할 출발점

[nand/N28](V-nand-N28.md) · [nand/N32](V-nand-N32.md) · [nand/N33](V-nand-N33.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [missing · unallocated](PNR-missing.md)

[상태 해석](../method.md)

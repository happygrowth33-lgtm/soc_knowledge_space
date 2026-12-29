# Find the limit of error correction

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`IP-nand-N28` · [Guide](../guide.md) · [Design status](../../index.html)

Inject faults below, at and above the correction limit and check both the data and the reported result.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N28)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-nand-N28 → [V-nand-N28](V-nand-N28.md)

Physical design · [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-ECC.md) and [Passed](V-nand-N28.md) for this requirement.

## 설계 기록 · 코드워드의 오류 정정 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `nand/N28` → [검증 pass](V-nand-N28.md)

## 판정할 조건

64 B 워드에서 정정 범위인 6셀 이내 오류는 원본으로 복구하고 최종 정정 불가 판정이면 0x4로 응답하며 데이터를 숨긴다.

## 출처

HBF07.p019.b06.s01 · docs/design/hbf_read.md:77

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`full` · 등록된 ECC 회귀 범위만 충족한다. 잔류 오류율은 별도다.

- [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)

## 추적

[시험·증거·보류 사유](V-nand-N28.md) → [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-REF-01](IP-NAND-REF-01.md) · [NAND-ECC-01](IP-NAND-ECC-01.md) · [NAND-ECC-02](IP-NAND-ECC-02.md)

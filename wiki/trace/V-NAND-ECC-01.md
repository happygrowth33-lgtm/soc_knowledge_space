# Make room for error correction

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`V-NAND-ECC-01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

A 4 KiB page holds 64 codewords. Each needs eight extra bytes. Reject layouts with less than 512 spare bytes plus any required metadata.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ECC-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [IP-NAND-ECC-01](IP-NAND-ECC-01.md) → V-NAND-ECC-01

## Source and evidence

[SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [Read recovery](SS-MARGIN.md)

### Physical targets

[hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[media](PNR-media.md) · External review

## 설계 기록 · BCH 저장 공간 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [NAND-ECC-01](IP-NAND-ECC-01.md) → V-NAND-ECC-01

**신규 검증 · 시험 예정**

SLC 기준 부품은 현 형식의 직접 저장에 부족하다.

## 시험과 합격 기준

256 B와 512 B spare, 추가 메타데이터 0·1 B 경계에서 허용 조합만 쓰고 재독출한 데이터와 검사 비트를 대조한다.

## 기존 시험을 조사할 출발점

[nand/N19](V-nand-N19.md) · [nand/N28](V-nand-N28.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)

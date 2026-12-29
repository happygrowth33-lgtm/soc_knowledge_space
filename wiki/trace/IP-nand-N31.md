# Warn when a read needs substantial correction

**Micro Architecture Planning** · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`IP-nand-N31` · [Guide](../guide.md) · [Design status](../../index.html)

Return valid corrected data and raise the configured warning when the correction threshold is reached.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N31)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-nand-N31 → [V-nand-N31](V-nand-N31.md)

Physical design · [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_read.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L36)

Review the [subsystem test](SS-ECC.md) and [Passed](V-nand-N31.md) for this requirement.

## 설계 기록 · 고정정 워드 경고와 데이터 유효성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `nand/N31` → [검증 pass](V-nand-N31.md)

## 판정할 조건

정정은 성공했으나 셀 오류 수가 경고 기준을 넘으면 0x5 정보 2와 올바른 데이터를 함께 반환한다.

## 출처

docs/design/hbf_read.md:36

## 구현 기준선

`full` · 정정 경고와 복구 불가 응답을 구분한다.

- [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)

## 추적

[시험·증거·보류 사유](V-nand-N31.md) → [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-ECC-04](IP-NAND-ECC-04.md)

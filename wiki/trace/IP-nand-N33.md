# Measure errors that remain after correction

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`IP-nand-N33` · [Guide](../guide.md) · [Design status](../../index.html)

Report the observed error rate, sample size and confidence bound for the target workload.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N33)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-nand-N33 → [V-nand-N33](V-nand-N33.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-ECC.md) and [Needs evidence](V-nand-N33.md) for this requirement.

## 설계 기록 · 정정 후 비트 오류율 한계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `nand/N33` → [검증 gap](V-nand-N33.md)

## 판정할 조건

표 33의 UBER 10⁻¹⁶ 목표에 대해 승인된 시험 조건과 신뢰수준에서 상한을 입증한다.

## 출처

HBF07.p106.t01.r02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 단일 디코더 회귀로는 이 희귀 오류율을 입증할 수 없다.

- [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)

## 추적

[시험·증거·보류 사유](V-nand-N33.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-ECC-02](IP-NAND-ECC-02.md)

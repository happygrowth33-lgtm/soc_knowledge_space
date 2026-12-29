# Measure how wear and heat affect cell errors

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`IP-nand-N32` · [Guide](../guide.md) · [Design status](../../index.html)

Collect raw error distributions across temperature, retention time and erase cycles using real media.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N32)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-nand-N32 → [V-nand-N32](V-nand-N32.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-ECC.md) and [Needs evidence](V-nand-N32.md) for this requirement.

## 설계 기록 · 수명·온도별 원시 셀 오류 분포

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `nand/N32` → [검증 gap](V-nand-N32.md)

## 판정할 조건

공급사 측정 분포와 비교해 마모·보존시간·온도별 오류 꼬리와 레벨 이동이 승인 오차 안에 들어야 한다.

## 출처

HBF07.p106.t01.r02 · docs/design/hbf_read.md:66

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 현재 시험은 오류 생성 모델의 동작을 확인한다. 보정용 실측 데이터가 필요하다.

- [tb/hbf_boot/nand_full.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L26)

## 추적

[시험·증거·보류 사유](V-nand-N32.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-ECC-02](IP-NAND-ECC-02.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md)

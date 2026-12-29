# Restore the original data after scrambling

**Micro Architecture Planning** · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-nand-N26` · [Guide](../guide.md) · [Design status](../../index.html)

Check the order of scrambling and error correction on both write and read paths.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N26)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N26 → [V-nand-N26](V-nand-N26.md)

Physical design · [hbf_dat](PNR-hbf_dat.md) · [hbf_rd_core](PNR-hbf_rd_core.md)

## Source and acceptance

[hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N26.md) for this requirement.

## 설계 기록 · NAND 데이터 스크램블 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N26` → [검증 gap](V-nand-N26.md)

## 판정할 조건

기록 시 스크램블 뒤 ECC를 적용하고 판독 시 역순으로 처리해 페이지·플레인·워드별 원본을 복원한다.

## 출처

docs/design/hbf_read.md:66

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`partial` · 기준 패턴은 모델에서 확인했다. 실제 저장 경로와 전체 형상 비교가 남았다.

- [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- [rtl/hbf/hbf_scr.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_scr.sv#L1)

## 추적

[시험·증거·보류 사유](V-nand-N26.md) → [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

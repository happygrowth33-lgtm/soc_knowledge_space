# Reject invalid page writes

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-nand-N22` · [Guide](../guide.md) · [Design status](../../index.html)

Detect writes to an unerased page, an out-of-order page or an incomplete page.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N22)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N22 → [V-nand-N22](V-nand-N22.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N22.md) for this requirement.

## 설계 기록 · 미소거·역순·불완전 페이지 기록 금지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N22` → [검증 gap](V-nand-N22.md)

## 판정할 조건

미소거 페이지, 순서 역전, 데이터 부족 상태에서 물리 프로그램 명령이 수락되지 않아야 한다.

## 출처

docs/design/hbf_read.md:72

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`partial` · 모델은 위반을 검출한다. 실제 명령 차단의 종단 검증은 남아 있다.

- [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)
- [tb/hbf_boot/nand_full.sv L472](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L472)

## 추적

[시험·증거·보류 사유](V-nand-N22.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-ONFI-04](IP-NAND-ONFI-04.md)

# Honor program and erase timing

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-nand-N21` · [Guide](../guide.md) · [Design status](../../index.html)

Check the busy interval, completion time and error status for each operation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N21)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N21 → [V-nand-N21](V-nand-N21.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L55) · [hbf_read.md L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L58)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N21.md) for this requirement.

## 설계 기록 · 프로그램·소거 타이밍과 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N21` → [검증 gap](V-nand-N21.md)

## 판정할 조건

프로그램과 소거의 busy 구간 및 완료·실패 표시는 공급사 tPROG·tERS 한계 안에서 일치해야 한다.

## 출처

docs/design/hbf_read.md:55 · docs/design/hbf_read.md:58

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 공급사 코너 데이터가 없어 설정 가능한 모델로만 시험했다.

- [tb/hbf_boot/nand_full.sv L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L296)

## 추적

[시험·증거·보류 사유](V-nand-N21.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-ONFI-04](IP-NAND-ONFI-04.md)

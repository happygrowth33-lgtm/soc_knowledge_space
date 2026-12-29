# Keep a valid mapping across a warm reset

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N13` · [Guide](../guide.md) · [Design status](../../index.html)

Reuse the retained table only when it still passes the integrity and configuration checks.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N13)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N13 → [V-nand-N13](V-nand-N13.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_boot.sv L6](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L6) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N13.md) for this requirement.

## 설계 기록 · 웜 리셋의 유효 RAM 표 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N13` → [검증 pass](V-nand-N13.md)

## 판정할 조건

서비스 중 웜 리셋으로 유효한 RAM 표가 이전 NAND 사본으로 되돌아가지 않아야 한다.

## 출처

rtl/hbf/hbf_boot.sv:6 · docs/design/hbf_die.md:151

## 구현 기준선

`full` · warm 경로에서 기존 표를 정리하고 재사용한다.

- [rtl/hbf/hbf_boot.sv L429](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L429)
- [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

## 추적

[시험·증거·보류 사유](V-nand-N13.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

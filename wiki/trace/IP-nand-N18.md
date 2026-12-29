# Choose the newest valid copy after a counter wraps

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N18` · [Guide](../guide.md) · [Design status](../../index.html)

Compare generations across rollover and reject ambiguous or incomplete copies.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N18)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N18 → [V-nand-N18](V-nand-N18.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16) · [hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L448)

Review the [subsystem test](SS-BOOT.md) and [Needs evidence](V-nand-N18.md) for this requirement.

## 설계 기록 · 사본 일련번호 순환과 세대 충돌

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N18` → [검증 gap](V-nand-N18.md)

## 판정할 조건

일련번호 순환 직전과 직후, 같은 번호와 다른 내용의 사본이 공존할 때 모호한 사본을 정상으로 복원하지 않는다.

## 출처

rtl/hbf/hbf_boot.sv:16 · rtl/hbf/hbf_boot.sv:448

## 구현 기준선

`partial` · 검사합이 같다고 순환 경계의 최신성까지 보장되지는 않는다.

- [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- [rtl/hbf/hbf_boot.sv L724](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L724)

## 추적

[시험·증거·보류 사유](V-nand-N18.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

## FW 레지스터

[COPY](../fw/registers.md#copy)

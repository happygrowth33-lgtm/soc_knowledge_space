# Tell a clean shutdown from a power failure

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N12` · [Guide](../guide.md) · [Design status](../../index.html)

Use the saved metadata to choose the correct recovery path when power returns.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N12)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N12 → [V-nand-N12](V-nand-N12.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [hbf_boot.sv L11](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L11)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N12.md) for this requirement.

## 설계 기록 · 정상 종료와 서비스 중 전원 상실 구분

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N12` → [검증 pass](V-nand-N12.md)

## 판정할 조건

정상 종료 후 재기동하면 저장한 표와 유효 내용을 보존한다. 비정상 전원 상실 후에는 마지막 사본의 마모·불량 정보를 복원하며 무효 내용을 보장하지 않는다.

## 출처

docs/design/hbf_die.md:151 · rtl/hbf/hbf_boot.sv:11

## 구현 기준선

`full` · 안전 종료 마커를 사용한다. 장기 비휘발성 보증과는 별개다.

- [rtl/hbf/hbf_boot.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L376)
- [rtl/hbf/hbf_boot.sv L656](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L656)

## 추적

[시험·증거·보류 사유](V-nand-N12.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

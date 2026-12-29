# Explore a 3 µs read with XL-FLASH

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`IP-NAND-REF-04` · [Guide](../guide.md) · [Design status](../../index.html)

KIOXIA reports a 3 µs average for the Gen3 prototype. Model that case separately until the page size, tail latency and independent plane count are known.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-REF-04)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → IP-NAND-REF-04 → [V-NAND-REF-04](V-NAND-REF-04.md)

Physical design · [model](PNR-model.md) · [media](PNR-media.md)

## Source and acceptance

[XL-FLASH](https://www.kioxia.com/en-jp/business/memory/xlflash.html) · [XL-FLASH Gen3](https://www.kioxia.com/en-jp/business/news/2026/20261125-1.html)

Review the [subsystem test](SS-PROFILE.md) and [Test planned](V-NAND-REF-04.md) for this requirement.

## 설계 기록 · XL-FLASH Gen3 저지연 비교

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → NAND-REF-04 → [시험 예정](V-NAND-REF-04.md)

**신규 설계 조건 · 검토 초안**

프로토타입의 평균 읽기 3 µs를 비교점으로 둔다. 기존 제품군의 16-plane·4 KB와 Gen3의 형상, 평균 지연과 최악 tR을 섞지 않는다.

## 근거와 적용 판본

[KIOXIA XL-FLASH 제품군 공개 특성](https://www.kioxia.com/en-jp/business/memory/xlflash.html) · [KIOXIA XL-FLASH Gen3 프로토타입 평균 지연](https://www.kioxia.com/en-jp/business/news/2026/20261125-1.html)

## 기존 설계와의 관계

[nand/N20](IP-nand-N20.md) · [need/rate](IP-hbf-rate.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · NAND-REF-04

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-REF-04.md) → [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md)

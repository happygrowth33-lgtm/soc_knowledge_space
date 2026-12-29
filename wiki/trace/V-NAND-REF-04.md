# Explore a 3 µs read with XL-FLASH

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`V-NAND-REF-04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

KIOXIA reports a 3 µs average for the Gen3 prototype. Model that case separately until the page size, tail latency and independent plane count are known.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-REF-04)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [IP-NAND-REF-04](IP-NAND-REF-04.md) → V-NAND-REF-04

## Source and evidence

[XL-FLASH](https://www.kioxia.com/en-jp/business/memory/xlflash.html) · [XL-FLASH Gen3](https://www.kioxia.com/en-jp/business/news/2026/20261125-1.html)

Integration test · [NAND selection](SS-PROFILE.md)

### Physical targets

[model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review

## 설계 기록 · XL-FLASH Gen3 저지연 비교

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [NAND-REF-04](IP-NAND-REF-04.md) → V-NAND-REF-04

**신규 검증 · 시험 예정**

제품군과 프로토타입의 측정 조건이 다르다.

## 시험과 합격 기준

Gen3 미공개 필드를 비운 채로 3 µs 민감도를 계산한다. 실측 판정에는 접근 단위·동시성·P50·P99·최대값을 요구한다.

## 기존 시험을 조사할 출발점

[nand/N20](V-nand-N20.md) · [need/rate](V-hbf-rate.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[model · not_applicable](PNR-model.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)

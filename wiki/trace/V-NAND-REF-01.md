# Check basic operations with SkyHigh SLC

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`V-NAND-REF-01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Use the 4 Gb S34ML04G3 as a reference for device discovery. A 4 KiB page has 256 spare bytes, too few for the current 512-byte error correction layout.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-REF-01)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [IP-NAND-REF-01](IP-NAND-REF-01.md) → V-NAND-REF-01

## Source and evidence

[SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34)

Integration test · [NAND selection](SS-PROFILE.md)

### Physical targets

[model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review

## 설계 기록 · 4 Gb SLC 기능 기준

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [NAND-REF-01](IP-NAND-REF-01.md) → V-NAND-REF-01

**신규 검증 · 시험 예정**

기하 구조 검증용이며 실장 증거는 없다.

## 시험과 합격 기준

모의 파라미터 페이지로 512 MiB를 복원하고 4 KiB+512 B 형식의 직접 쓰기 요청을 거부한다.

## 기존 시험을 조사할 출발점

[nand/N19](V-nand-N19.md) · [nand/N28](V-nand-N28.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[model · not_applicable](PNR-model.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)

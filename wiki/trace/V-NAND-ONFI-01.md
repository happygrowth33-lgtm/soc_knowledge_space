# Check the device before enabling writes

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`V-NAND-ONFI-01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Validate the ONFI signature, revision and checksum on each parameter page. Block writes and erases if no trustworthy copy remains.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-01)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [IP-NAND-ONFI-01](IP-NAND-ONFI-01.md) → V-NAND-ONFI-01

## Source and evidence

[ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17)

Integration test · [ONFI discovery](SS-ONFI.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned

## 설계 기록 · 부팅 시 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [NAND-ONFI-01](IP-NAND-ONFI-01.md) → V-NAND-ONFI-01

**신규 검증 · 시험 예정**

ONFI용 탐색기는 별도 설계 대상이다.

## 시험과 합격 기준

정상 사본과 손상 사본의 순서를 바꾼다. 유효 사본이 없거나 상충하면 쓰기와 소거가 한 번도 발행되지 않아야 한다.

## 기존 시험을 조사할 출발점

[nand/N10](V-nand-N10.md) · [nand/N19](V-nand-N19.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_boot · not_run](PNR-hbf_boot.md) / [missing · unallocated](PNR-missing.md)

[상태 해석](../method.md)

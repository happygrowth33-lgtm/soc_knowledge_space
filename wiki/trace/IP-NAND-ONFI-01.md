# Check the device before enabling writes

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`IP-NAND-ONFI-01` · [Guide](../guide.md) · [Design status](../../index.html)

Validate the ONFI signature, revision and checksum on each parameter page. Block writes and erases if no trustworthy copy remains.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-01)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → IP-NAND-ONFI-01 → [V-NAND-ONFI-01](V-NAND-ONFI-01.md)

Physical design · [hbf_boot](PNR-hbf_boot.md) · [missing](PNR-missing.md)

## Source and acceptance

[ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17)

Review the [subsystem test](SS-ONFI.md) and [Test planned](V-NAND-ONFI-01.md) for this requirement.

## 설계 기록 · 부팅 시 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → NAND-ONFI-01 → [시험 예정](V-NAND-ONFI-01.md)

**신규 설계 조건 · 검토 초안**

ONFI 경로는 서명, 지원 버전과 사본별 CRC를 검사하고 검증된 페이지에서 데이터·spare·LUN·블록 형상을 가져온다.

## 근거와 적용 판본

[ONFI p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf) · [ONFI p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf) · [SLC p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R)

## 기존 설계와의 관계

[nand/N10](IP-nand-N10.md) · [nand/N19](IP-nand-N19.md)

검토할 코드 · [rtl/hbf/hbf_boot.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md)

FW 관측점 · [VID](../fw/registers.md#vid) · [GEO_R1](../fw/registers.md#geo_r1) · [GEO_R2](../fw/registers.md#geo_r2)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ONFI-01.md) → [hbf_boot · not_run](PNR-hbf_boot.md) / [missing · unallocated](PNR-missing.md)

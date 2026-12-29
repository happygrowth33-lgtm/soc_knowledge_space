# Train at a speed both ends support

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`IP-NAND-ONFI-02` · [Guide](../guide.md) · [Design status](../../index.html)

Try up to 4,800 MT/s only on a compatible ONFI 6.0 device. For an 8-bit bus, 4.8 GB/s is the raw ceiling before overhead.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-02)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → IP-NAND-ONFI-02 → [V-NAND-ONFI-02](V-NAND-ONFI-02.md)

Physical design · [phy](PNR-phy.md) · [missing](PNR-missing.md)

## Source and acceptance

[ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1)

Review the [subsystem test](SS-ONFI.md) and [If selected](V-NAND-ONFI-02.md) for this requirement.

## 설계 기록 · ONFI 6.0 고속 모드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → NAND-ONFI-02 → [조건부](V-NAND-ONFI-02.md)

**신규 설계 조건 · 검토 초안**

선택 PHY는 호스트와 장치의 지원 교집합에서 모드를 협상한다. 4,800 MT/s는 상한 시험점이며 구형 SLC에는 광고하지 않는다.

## 근거와 적용 판본

[ONFI 6.0 온라인 규격 · 2025-12-18](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SLC p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R)

## 기존 설계와의 관계

[nand/N20](IP-nand-N20.md) · [nand/N27](IP-nand-N27.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ONFI-02.md) → [phy · external](PNR-phy.md) / [missing · unallocated](PNR-missing.md)

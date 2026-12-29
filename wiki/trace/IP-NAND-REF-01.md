# Check basic operations with SkyHigh SLC

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`IP-NAND-REF-01` · [Guide](../guide.md) · [Design status](../../index.html)

Use the 4 Gb S34ML04G3 as a reference for device discovery. A 4 KiB page has 256 spare bytes, too few for the current 512-byte error correction layout.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-REF-01)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → IP-NAND-REF-01 → [V-NAND-REF-01](V-NAND-REF-01.md)

Physical design · [model](PNR-model.md) · [media](PNR-media.md)

## Source and acceptance

[SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34)

Review the [subsystem test](SS-PROFILE.md) and [Test planned](V-NAND-REF-01.md) for this requirement.

## 설계 기록 · 4 Gb SLC 기능 기준

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → NAND-REF-01 → [시험 예정](V-NAND-REF-01.md)

**신규 설계 조건 · 검토 초안**

x8 S34ML04G3의 4,096+256 B, 64페이지/블록, 2,048블록, 1 LUN과 단일 플레인 tR 대표 55 µs·최대 350 µs를 분리 저장한다.

## 근거와 적용 판본

[SLC p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [SLC p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [SLC p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R)

## 기존 설계와의 관계

[nand/N19](IP-nand-N19.md) · [nand/N28](IP-nand-N28.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · NAND-REF-01

FW 관측점 · [GEO_R1](../fw/registers.md#geo_r1)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-REF-01.md) → [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md)

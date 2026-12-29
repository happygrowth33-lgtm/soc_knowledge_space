# Check the ready signal at timing limits

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`IP-NAND-ONFI-04` · [Guide](../guide.md) · [Design status](../../index.html)

Try reads, programs, erases and resets just before and after each timing limit. Reject early completions and unintended repeats.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-04)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → IP-NAND-ONFI-04 → [V-NAND-ONFI-04](V-NAND-ONFI-04.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md) · [media](PNR-media.md)

## Source and acceptance

[SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107)

Review the [subsystem test](SS-ONFI.md) and [Test planned](V-NAND-ONFI-04.md) for this requirement.

## 설계 기록 · 타이밍·순서·장애 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → NAND-ONFI-04 → [시험 예정](V-NAND-ONFI-04.md)

**신규 설계 조건 · 검토 초안**

선택 장치의 tR·tPROG·tBERS, R/B, 페이지 프로그램 순서와 중복 명령 제약을 형상별로 적용한다.

## 근거와 적용 판본

[SLC p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [ONFI p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf)

## 기존 설계와의 관계

[nand/N08](IP-nand-N08.md) · [nand/N21](IP-nand-N21.md) · [nand/N22](IP-nand-N22.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [STAT](../fw/registers.md#stat) · [WRCFG](../fw/registers.md#wrcfg)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ONFI-04.md) → [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) / [media · external](PNR-media.md)

# Boot and recovery

`SS-BOOT` · [Guide](../guide.md) · [Design status](../../index.html)

Apply the factory defect map and load the latest complete mapping table after a power loss.

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-BOOT · [Open this subsystem](../../index.html#arch/SS-BOOT)

## Sources and test procedure

[HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

**Test setup** · Interrupt each step of a mapping-table save, corrupt one copy and restart. Compare with an orderly shutdown that reached SHST complete.

**Pass criterion** · A clean restart restores all acknowledged pages. After interruption the controller selects a complete valid copy or reports recovery failure. A partial table never becomes active.

**Save for review** · Table sequence and integrity results, COPY selection, shutdown state and post-boot readback

Example · [nand/N12](IP-nand-N12.md) → [Passed](V-nand-N12.md) → [hbf_boot](PNR-hbf_boot.md) · Block accepted

## Baseline review · 11 requirements

3 need evidence · 8 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/nand_init](IP-hbf-nand_init.md) | [hbf_requirements.toml L184](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L184) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [+5 more](IP-hbf-nand_init.md) | Initialize the core dies and rebuild the required mapping state. Keep user traffic out until the channel is ready. | [Needs evidence](V-hbf-nand_init.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [need/stop](IP-hbf-stop.md) | [hbf_requirements.toml L285](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L285) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [+1 more](IP-hbf-stop.md) | Stop accepting work, finish pending operations and save the mapping. Verify the shutdown status and recovered data at the next boot. | [Needs evidence](V-hbf-stop.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N10](IP-nand-N10.md) | [hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Check the reset and initialization sequence for every die before the first data access. | [Passed](V-nand-N10.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N11](IP-nand-N11.md) | [hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [hbf_die.md L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L78) | Read factory marks and confirm that the initial mapping never assigns a defective block. | [Passed](V-nand-N11.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N12](IP-nand-N12.md) | [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [hbf_boot.sv L11](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L11) | Use the saved metadata to choose the correct recovery path when power returns. | [Passed](V-nand-N12.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N13](IP-nand-N13.md) | [hbf_boot.sv L6](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L6) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) | Reuse the retained table only when it still passes the integrity and configuration checks. | [Passed](V-nand-N13.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N14](IP-nand-N14.md) | [hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16) | Change the geometry and confirm the boot path refuses the incompatible table. | [Passed](V-nand-N14.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N15](IP-nand-N15.md) | [hbf_boot.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L10) · [hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16) | Interrupt the save at each step. On restart, use only a complete, valid copy. | [Passed](V-nand-N15.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N16](IP-nand-N16.md) | [hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12) | Isolate the failed block and protect the last usable copy of the mapping. | [Passed](V-nand-N16.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N17](IP-nand-N17.md) | [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [hbf_boot.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L153) | Try the allowed read levels in sequence and report failure when no valid copy can be recovered. | [Passed](V-nand-N17.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N18](IP-nand-N18.md) | [hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16) · [hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L448) | Compare generations across rollover and reject ambiguous or incomplete copies. | [Needs evidence](V-nand-N18.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |

## 설계 기록 · 부팅과 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-BOOT

공장 불량 정보를 반영하고 전원 상실 후 완결된 최신 매핑 표를 선택한다.

11건 · gap 3 · pass 8

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/nand_init](IP-hbf-nand_init.md) | 전원 인가 후 NAND 초기화 | partial | [gap](V-hbf-nand_init.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [need/stop](IP-hbf-stop.md) | 정상 종료와 테이블 보존 | full | [gap](V-hbf-stop.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N10](IP-nand-N10.md) | NAND 전원 인가 초기화 | full | [pass](V-nand-N10.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N11](IP-nand-N11.md) | 공장 불량 마크에서 초기 매핑 생성 | full | [pass](V-nand-N11.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N12](IP-nand-N12.md) | 정상 종료와 서비스 중 전원 상실 구분 | full | [pass](V-nand-N12.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N13](IP-nand-N13.md) | 웜 리셋의 유효 RAM 표 유지 | full | [pass](V-nand-N13.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N14](IP-nand-N14.md) | 다른 형상의 저장 표 거부 | full | [pass](V-nand-N14.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N15](IP-nand-N15.md) | 불완전한 안전 종료 사본 배제 | full | [pass](V-nand-N15.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N16](IP-nand-N16.md) | 부팅 표 기록 실패 블록 격리 | full | [pass](V-nand-N16.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N17](IP-nand-N17.md) | 저장 표 읽기 레벨 재시도 | full | [pass](V-nand-N17.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N18](IP-nand-N18.md) | 사본 일련번호 순환과 세대 충돌 | partial | [gap](V-nand-N18.md) | [hbf_boot · accepted](PNR-hbf_boot.md) |

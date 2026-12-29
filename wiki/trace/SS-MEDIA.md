# NAND device model

`SS-MEDIA` · [Guide](../guide.md) · [Design status](../../index.html)

Match the chosen device’s layout, timing, pins and command rules. Record the assumptions behind the model.

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-MEDIA · [Open this subsystem](../../index.html#arch/SS-MEDIA)

## Sources and test procedure

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43)

**Test setup** · Read the reported geometry and probe first and last addresses of each die, plane, block and page. Try one address beyond capacity.

**Pass criterion** · Every legal address maps to the intended page without aliasing. The next address beyond capacity fails with 0x1. Model assumptions and device parameters remain distinguishable.

**Save for review** · Device profile, geometry registers, address decoder dump and boundary test results

Example · [nand/N19](IP-nand-N19.md) → [Needs evidence](V-nand-N19.md) → [media](PNR-media.md) · Separate scope

## Baseline review · 9 requirements

8 need evidence · 1 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [nand/N19](IP-nand-N19.md) | [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) | Match the reported page, block and plane sizes to the device and to the address decoder. | [Needs evidence](V-nand-N19.md) | [media](PNR-media.md) · Separate scope |
| [nand/N20](IP-nand-N20.md) | [hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54) · [hbf_read.md L56](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L56) | Check the read latency and the two data latches. A new sense must leave a transfer in progress intact. | [Needs evidence](V-nand-N20.md) | [media](PNR-media.md) · Separate scope |
| [nand/N21](IP-nand-N21.md) | [hbf_read.md L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L55) · [hbf_read.md L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L58) | Check the busy interval, completion time and error status for each operation. | [Needs evidence](V-nand-N21.md) | [media](PNR-media.md) · Separate scope |
| [nand/N22](IP-nand-N22.md) | [hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72) | Detect writes to an unerased page, an out-of-order page or an incomplete page. | [Needs evidence](V-nand-N22.md) | [media](PNR-media.md) · Separate scope |
| [nand/N23](IP-nand-N23.md) | [hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [hbf_die.md L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L78) | Mark a block as defective before startup and check that normal requests never select it. | [Passed](V-nand-N23.md) | [media](PNR-media.md) · Separate scope |
| [nand/N24](IP-nand-N24.md) | [hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12) | Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks. | [Needs evidence](V-nand-N24.md) | [media](PNR-media.md) · Separate scope |
| [nand/N25](IP-nand-N25.md) | [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) · [hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72) | Exercise the last valid block and the first invalid one. Invalid requests must never reach a real block. | [Needs evidence](V-nand-N25.md) | [media](PNR-media.md) · Separate scope |
| [nand/N27](IP-nand-N27.md) | [hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54) | Replay the same commands against the two models and compare the pin timing and responses. | [Needs evidence](V-nand-N27.md) | [media](PNR-media.md) · Separate scope |
| [nand/N26](IP-nand-N26.md) | [hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66) | Check the order of scrambling and error correction on both write and read paths. | [Needs evidence](V-nand-N26.md) | [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed |

## 설계 기록 · NAND 코어 모델과 장치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-MEDIA

기하 구조, 핀, 타이밍과 명령 제약을 구현하고 실제 셀 물성과 모델 가정을 분리한다.

9건 · gap 8 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [nand/N19](IP-nand-N19.md) | 페이지·블록·플레인 형상 일치 | partial | [gap](V-nand-N19.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N20](IP-nand-N20.md) | 센스 지연과 이중 래치 | unknown | [gap](V-nand-N20.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N21](IP-nand-N21.md) | 프로그램·소거 타이밍과 상태 | unknown | [gap](V-nand-N21.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N22](IP-nand-N22.md) | 미소거·역순·불완전 페이지 기록 금지 | partial | [gap](V-nand-N22.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N23](IP-nand-N23.md) | 공장 불량 블록 접근 차단 | full | [pass](V-nand-N23.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N24](IP-nand-N24.md) | 프로그램·소거 도중의 전원 차단 내성 | partial | [gap](V-nand-N24.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N25](IP-nand-N25.md) | 존재하지 않는 물리 블록 주소 | partial | [gap](V-nand-N25.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N27](IP-nand-N27.md) | 레거시·전체 코어 모델 핀 호환 | unknown | [gap](V-nand-N27.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N26](IP-nand-N26.md) | NAND 데이터 스크램블 순서 | partial | [gap](V-nand-N26.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |

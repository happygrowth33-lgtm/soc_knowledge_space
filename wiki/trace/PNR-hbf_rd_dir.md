# Read directory

`PNR-hbf_rd_dir` · [Guide](../guide.md) · [Design status](../../index.html)

Track reads for a quarter of the channel’s planes.

**Original review note** · The read plane now handles retries and read ownership differently.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_rd_dir)

## New OpenROAD run on Google Cloud

The earlier layout covers a different design. These measurements use the revised read plane, a standalone floorplan, a 900 ps target and extracted parasitics.

| Block | Corner | Setup (ps) | Hold (ps) | Route violations | Electrical violations | Result |
| --- | --- | --- | --- | --- | --- | --- |
| [hbf_rd_plane](../../runs/2026-12-29-retry/asap7/plane_16_ff/route.log) | FF | 287.715 | 6.744 | 0 | 0 | Timing met |
| [hbf_rd_plane](../../runs/2026-12-29-retry/asap7/plane_16_ss/route.log) | SS | 41.119 | 21.156 | 0 | 0 | Timing met |
| [hbf_rd_dir](../../runs/2026-12-30-directory/asap7/focus_ss/route.log) | SS | -712.413 | 32.84 | 0 | 18 | Setup open |
| [hbf_rd_dir](../../runs/2026-12-30-directory/asap7/focus_ff/route.log) | FF | -189.682 | 8.127 | 0 | 14 | Setup open |

[Directory implementation](../../runs/2026-12-30-directory/README.md#physical-design) · [Earlier plane and directory](../../runs/2026-12-29-retry/README.md#physical-design)

## 설계 기록 · hbf_rd_dir

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

directory of a quarter of the planes

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3 | 28,098 |  | 1,203 / 793 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

하위 hbf_rd_plane의 재시도 상태와 판독 소유권이 변경되었다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) |
| [need/retry](IP-hbf-retry.md) | 읽기 전압을 바꿔 재시도 | partial | [gap](V-hbf-retry.md) |
| [nand/N29](IP-nand-N29.md) | 호스트·자동 판독 재시도 | full | [pass](V-nand-N29.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | 적응형 읽기와 매핑 세대 | unassessed | [차단](V-NAND-ECC-03.md) |

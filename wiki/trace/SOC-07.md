# Compare NAND devices on equal terms

`SOC-07` · [Guide](../guide.md) · [Design status](../../index.html)

Keep a separate profile for each device. Enable only the commands, timings and geometry that its data supports.

Architecture goal · [ARD-07](ARD-07.md)

| Subsystem | What it must do |
| --- | --- |
| [NAND selection](SS-PROFILE.md) | Distinguish measured device data from prototype results, announcements and project targets. |
| [ONFI discovery](SS-ONFI.md) | Validate each parameter page before selecting a supported mode. Test the core bus separately. |

## How to verify this SoC requirement

[ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Validate identification and redundant parameter pages. Reject inconsistent geometry, unsupported timing and unknown commands before enabling program or erase. Replace the profile and repeat discovery with no stale settings carried forward.

9 requirements across 2 subsystems · 3 blocked · 1 if selected · 5 planned

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-PROFILE · NAND selection](SS-PROFILE.md) | [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) | [NAND-REF-01](IP-NAND-REF-01.md) | Unpublished fields remain unknown. The SkyHigh 4 KiB page with 256 spare bytes fails the 512-byte ECC budget. A model or announcement cannot enable device-specific production settings. | [Test planned](V-NAND-REF-01.md) | [model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review |
| [SS-ONFI · ONFI discovery](SS-ONFI.md) | [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) | [NAND-ONFI-01](IP-NAND-ONFI-01.md) | Only a supported, validated device configuration enables writes and erases. Invalid signatures, CRC errors or unresolved conflicts leave destructive commands disabled. | [Test planned](V-NAND-ONFI-01.md) | [hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned |

Open question · Obtain the exact supplier part, timing limits, spare bytes, LUN concurrency and error model. A generation name alone cannot select a production profile.

## 설계 기록 · 교체 가능한 NAND 모델과 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → SOC-07

5개 프로파일별 출처, 검증 범위와 미정 파라미터를 보존한다. ONFI 장치와 내부 코어 버스를 분리하고 검증된 형상·타이밍·명령 조합만 허용한다.

프로파일 교체 전후 탐색·거부 시험, 단위·출처 검사, FW 호환성 표가 필요하다. 발표 수치만으로 실제 다이의 보장값을 채우지 않는다.

## 하위 검증 계획

9건 · 시험 예정 5 · 조건부 1 · 차단 3

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [NAND 후보와 근거](SS-PROFILE.md) | 장치·발표·프로토타입·설계 가정의 경계를 유지하고 같은 단위와 출처로 조회한다. | 5 |
| [ONFI 장치 탐색과 전송](SS-ONFI.md) | 파라미터 페이지를 검증한 후 해당 장치가 광고한 모드만 선택한다. 코어 버스와 변환 계층을 따로 시험한다. | 4 |

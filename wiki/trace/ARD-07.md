# Compare NAND devices on equal terms

`ARD-07` · [Guide](../guide.md) · [Design status](../../index.html)

Keep a separate profile for each device. Enable only the commands, timings and geometry that its data supports.

SoC requirement · [SOC-07](SOC-07.md)

## Which NAND devices can we configure without guessing their capabilities?

A public production announcement, a prototype measurement and a device data sheet answer different questions. Firmware needs an explicit profile before enabling operations that change the medium.

**Source references** · [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

### Operating conditions

Track five profiles separately. SkyHigh SLC is a discovery reference. The two SK hynix entries represent different generations. KIOXIA provides a prototype comparison. The custom HBF core is a design model. The captured interface document is ONFI 2.2.

### What must pass

Validate identification and redundant parameter pages. Reject inconsistent geometry, unsupported timing and unknown commands before enabling program or erase. Replace the profile and repeat discovery with no stale settings carried forward.

### Firmware responsibilities

Log device ID, revision, source of each geometry value, checksum results and selected mode. Leave unpublished values unknown. Keep the internal core bus separate from raw ONFI transfers.

### What remains open

Obtain the exact supplier part, timing limits, spare bytes, LUN concurrency and error model. A generation name alone cannot select a production profile.

## From the SoC to the physical blocks

9 requirements across 2 subsystems · 3 blocked · 1 if selected · 5 planned

**Blocked reviews** · [NAND-REF-02](V-NAND-REF-02.md) · [NAND-REF-03](V-NAND-REF-03.md) · [NAND-REF-05](V-NAND-REF-05.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-PROFILE · NAND selection](SS-PROFILE.md) | [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) | [NAND-REF-01](IP-NAND-REF-01.md) | Unpublished fields remain unknown. The SkyHigh 4 KiB page with 256 spare bytes fails the 512-byte ECC budget. A model or announcement cannot enable device-specific production settings. | [Test planned](V-NAND-REF-01.md) | [model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review |
| [SS-ONFI · ONFI discovery](SS-ONFI.md) | [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) | [NAND-ONFI-01](IP-NAND-ONFI-01.md) | Only a supported, validated device configuration enables writes and erases. Invalid signatures, CRC errors or unresolved conflicts leave destructive commands disabled. | [Test planned](V-NAND-ONFI-01.md) | [hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [media](PNR-media.md) | External review | 6 | — |
| [missing](PNR-missing.md) | Unassigned | 3 | — |
| [model](PNR-model.md) | Not applicable | 3 | — |
| [package](PNR-package.md) | External review | 1 | — |
| [phy](PNR-phy.md) | External review | 1 | — |
| [hbf_boot](PNR-hbf_boot.md) | Not run (previously block accepted) | 1 | — |
| [hbf_cmd](PNR-hbf_cmd.md) | Not run (previously block accepted) | 2 | — |
| [hbf_dat](PNR-hbf_dat.md) | Not run (previously clock tree) | 1 | The write plane now handles ownership and preemption differently. |
| [hbf_wr_ctl](PNR-hbf_wr_ctl.md) | Not run (previously block accepted) | 1 | Check the write directory connections and timing. |

Related goals · [ARD-03](ARD-03.md) · [ARD-08](ARD-08.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-07)

## 설계 기록 · 교체 가능한 NAND 모델과 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

저장 매체 후보의 성능·용량과 인터페이스를 같은 기준으로 비교하고, 검증용 장치와 제품 후보가 뒤섞이지 않게 한다.

## 근거

S34ML04G3와 ONFI 문서, SK hynix 321단·375단, KIOXIA XL-FLASH 공개 자료. 후보 5종은 프로젝트 선택이다.

## 배정된 SoC 요구사항

[SOC-07](SOC-07.md) · 5개 프로파일별 출처, 검증 범위와 미정 파라미터를 보존한다. ONFI 장치와 내부 코어 버스를 분리하고 검증된 형상·타이밍·명령 조합만 허용한다.

## 검토 조건

프로파일 교체 전후 탐색·거부 시험, 단위·출처 검사, FW 호환성 표가 필요하다. 발표 수치만으로 실제 다이의 보장값을 채우지 않는다.

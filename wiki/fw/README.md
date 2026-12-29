# FW 개발자 가이드

[Firmware walkthrough in English](../guide.md) · [Registers](../../index.html#fw/RDCFG) · [Errors and interrupts](../../index.html#fault/ST_UECC)

[설계 홈](../../README.md) · [SoC 현황 DB](../../db/README.md) · [기동과 복구](boot.md) · [채널 레지스터](registers.md) · [응답·IRQ](faults.md) · [HAL과 메일박스](hal.md)

이 가이드는 [설계 검토본의 제어 FW](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl)에 맞췄다. 주소는 프로젝트의 RV32 제어기와 HBF 모형을 기준으로 한다. KV260의 Linux 물리 주소로 사용하지 않는다. 가능한 채널 수는 시스템 전체 64개와 제어기별 최대 32개를 구분한다.

| 지금 필요한 일 | 첫 확인 | 이어서 볼 자료 |
|---|---|---|
| 호스트에서 명령을 보낸다 | [메일박스](hal.md)의 magic, version, done | [명령 인자와 완료 순서](boot.md) |
| 링크 기동이 멈췄다 | `PIN_IN`, `LINK(c, 0x8004)`, `BUCSTS` | [초기화 조건](../trace/V-ucie-1064.md) |
| 판독 설정을 변경한다 | [RDCFG](registers.md#rdcfg), [STAT.RDWAIT](registers.md#stat) | [페이지 이동 중의 재시도](../retry.md) |
| 읽기 `0x4` 또는 쓰기 `0x4`가 나왔다 | [응답 공간과 info](faults.md) | [읽기](../trace/V-nand-N30.md) · [쓰기](../trace/V-hbf-pending.md) |
| 인터럽트가 계속 들어온다 | [ISTAT](registers.md#istat)와 [IMASK](registers.md#imask) | [원인 비트 15개](faults.md) · [IRQ 조건](../trace/V-hbf-irq.md) |
| 배포 전 변경 영향을 확인한다 | [DB의 fw_status와 pnr_review](../../db/README.md) | [시험 근거](../lab.md) |
| NAND 부품을 바꾼다 | [후보별 확정값과 결손](../trace/profiles.md) | [장치 탐색과 쓰기 차단](../trace/V-NAND-ONFI-01.md) |
| UCIe FW를 검토한다 | [주소 공간과 원인 보존](../ucie.md) | [발견·로그·선택 기능](../trace/SS-LINKFW.md) |

## 채널 MMIO용 C 상수

[생성 헤더](../../include/hbf_regs.h)는 채널 오프셋, 바이트 길이와 한 32비트 워드에 들어가는 필드의 위치·마스크를 제공한다. 다음 코드는 이미 읽은 값을 해석한다. 실제 버스 함수, 메모리 장벽과 시간 제한은 플랫폼 드라이버가 담당한다.

```c
#include "hbf_regs.h"

static inline uint32_t max_read_level(uint32_t rdcfg)
{
    return (rdcfg & HBF_RDCFG_MAX_LVL_MASK) >> HBF_RDCFG_MAX_LVL_SHIFT;
}
```

- `*_OFFSET`은 레지스터의 시작점, `*_WORD_OFFSET`은 해당 필드의 32비트 워드 주소다. `*_SHIFT`는 워드 안에서의 비트 번호다.
- 32비트 경계를 넘는 필드는 [필드 표](registers.md)의 전체 폭을 확인한다. 헤더는 일부만 표현하는 마스크를 생성하지 않는다.
- `RO`와 `RW` 외에 `W1C`, `W0C`, `W1S`, `WO`가 있다. 의미가 섞인 레지스터에는 일반적인 읽기·수정·쓰기를 일괄 적용하지 않는다.
- `LOCKOUT.LOCK`은 전원 주기 동안 유지된다. `CTRL`은 명령성 비트이므로 이미 읽은 값을 되쓰지 않는다. `BUCR`은 키와 유효한 타입을 모두 검사한다.

[원문 판본과 HBF PDF 페이지](../../raw/README.md) · [설계에서 계산된 주소 표](../../data/fw.json)

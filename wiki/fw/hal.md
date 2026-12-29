# 컨트롤러 주소와 메일박스 ABI

[FW 홈](README.md) · [기동 절차](boot.md)

## 메일박스

이 표는 RV32 제어기 RAM의 `box_t` 레이아웃이다. `fault_t`의 멤버는 what, where, value, step 순이며 각각 32비트다.

| 멤버 | 오프셋 | 주소 | 개수 | 간격 B | 형식 |
| --- | --- | --- | --- | --- | --- |
| magic | 0x0 | 0x1001fc00 | 1 | 4 | u32 |
| version | 0x4 | 0x1001fc04 | 1 | 4 | u32 |
| autorun | 0x8 | 0x1001fc08 | 1 | 4 | u32 |
| cmd | 0xc | 0x1001fc0c | 1 | 4 | u32 |
| arg | 0x10 | 0x1001fc10 | 4 | 4 | u32 |
| state | 0x20 | 0x1001fc20 | 1 | 4 | u32 |
| done | 0x24 | 0x1001fc24 | 1 | 4 | u32 |
| result | 0x28 | 0x1001fc28 | 1 | 4 | u32 |
| stop | 0x2c | 0x1001fc2c | 1 | 4 | u32 |
| step | 0x30 | 0x1001fc30 | 1 | 4 | u32 |
| good | 0x34 | 0x1001fc34 | 1 | 4 | u32 |
| repeated | 0x38 | 0x1001fc38 | 1 | 4 | u32 |
| records | 0x3c | 0x1001fc3c | 1 | 4 | u32 |
| waits | 0x40 | 0x1001fc40 | 1 | 4 | u32 |
| step_cycles | 0x44 | 0x1001fc44 | 1 | 4 | u32 |
| step_worst | 0x48 | 0x1001fc48 | 1 | 4 | u32 |
| late | 0x4c | 0x1001fc4c | 1 | 4 | u32 |
| tokens | 0x50 | 0x1001fc50 | 1 | 4 | u32 |
| lost | 0x54 | 0x1001fc54 | 1 | 4 | u32 |
| wishes | 0x58 | 0x1001fc58 | 1 | 4 | u32 |
| blocks | 0x5c | 0x1001fc5c | 1 | 4 | u32 |
| pages | 0x60 | 0x1001fc60 | 1 | 4 | u32 |
| redone | 0x64 | 0x1001fc64 | 1 | 4 | u32 |
| windows | 0x68 | 0x1001fc68 | 1 | 4 | u32 |
| behind | 0x6c | 0x1001fc6c | 1 | 4 | u32 |
| hot | 0x70 | 0x1001fc70 | 1 | 4 | u32 |
| drops | 0x74 | 0x1001fc74 | 1 | 4 | u32 |
| barks | 0x78 | 0x1001fc78 | 1 | 4 | u32 |
| n_faults | 0x7c | 0x1001fc7c | 1 | 4 | u32 |
| fault | 0x80 | 0x1001fc80 | 16 | 16 | fault_t |
| lost_page | 0x180 | 0x1001fd80 | 16 | 4 | u32 |
| doubts | 0x1c0 | 0x1001fdc0 | 1 | 4 | u32 |

## 명령·상태·오류

| 기호 | 값 |
| --- | --- |
| B_FAILED | 4 |
| B_IDLE | 1 |
| B_LOADS | 3 |
| B_PLAYS | 2 |
| B_START | 0 |
| CMD_FLASH_UP | 3 |
| CMD_LOAD | 2 |
| CMD_NONE | 0 |
| CMD_PLAY | 1 |
| CMD_RAW | 5 |
| CMD_RESET | 6 |
| CMD_WANT | 4 |
| E_BAD_STEP | 4 |
| E_CMD | 11 |
| E_DMA | 5 |
| E_FLASH | 6 |
| E_NONE | 0 |
| E_PKT | 9 |
| E_PLACES | 2 |
| E_STEP | 3 |
| E_TABLE | 1 |
| E_TILE | 10 |
| E_TOKENS | 12 |
| E_TRAP | 7 |
| E_WATCHDOG | 8 |

## HAL 고정 주소

채널 번호, 스택 번호 또는 인덱스를 받는 주소는 [기동 절차](boot.md)와 HAL 정의를 확인한다.

| 기호 | 절대 주소 | HAL 소스 |
| --- | --- | --- |
| SOFT_IRQ | 0x02040000 | [L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L23) |
| TIMECMP_LO | 0x02044000 | [L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L24) |
| TIMECMP_HI | 0x02044004 | [L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L25) |
| TIME_LO | 0x0204BFF8 | [L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L26) |
| TIME_HI | 0x0204BFFC | [L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L27) |
| SYS_ID | 0x03000000 | [L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L30) |
| SYS_CONF | 0x03000004 | [L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L31) |
| SYS_SCRATCH | 0x03000008 | [L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L32) |
| SYS_RESTART | 0x0300000C | [L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L33) |
| WD_LIMIT | 0x03000010 | [L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L34) |
| WD_FEED | 0x03000014 | [L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L35) |
| WD_STATE | 0x03000018 | [L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L36) |
| SYS_IRQ | 0x0300001C | [L37](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L37) |
| UART_DATA | 0x03001000 | [L44](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L44) |
| UART_STATE | 0x03001004 | [L45](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L45) |
| UART_DIV | 0x03001008 | [L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L46) |
| UART_IRQ | 0x0300100C | [L47](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L47) |
| TX_XM | 0x20000048 | [L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L52) |
| TX_YM | 0x2000004C | [L53](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L53) |
| TX_SEND | 0x20000050 | [L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L54) |
| TX_STATE | 0x20000054 | [L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L55) |
| RX_HEAD | 0x200000C8 | [L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L58) |
| RX_COUNT | 0x200000CC | [L59](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L59) |
| PKT_WINDOW | 0x200000D0 | [L60](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L60) |
| WIN_AHEAD | 0x200000D4 | [L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L61) |
| WIN_SYNC | 0x200000D8 | [L62](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L62) |
| TX_TAKE | 0x200000DC | [L63](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L63) |
| PKT_WATCH | 0x200000E0 | [L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L64) |
| PKT_ERR | 0x200000E4 | [L65](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L65) |
| PKT_ROOMQ | 0x200000E8 | [L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L66) |
| DMA_ID | 0x30000000 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_SIZE | 0x30000004 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_IRQ | 0x30000008 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_STATE | 0x3000000C | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_SHARE | 0x30000010 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_PAGE | 0x30000014 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_WORD | 0x30000018 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_TAG | 0x3000001C | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_GO | 0x30000020 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_REFUSED | 0x30000024 | [L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L78) |
| DMA_BUSY | 0x30000028 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_DONE | 0x3000002C | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_ERR_PAGE | 0x30000030 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_ERR_CODE | 0x30000034 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_LOST | 0x30000038 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_WINDOW | 0x30000040 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_T_PROG | 0x30000050 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_T_ERASE | 0x30000054 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_T_READ | 0x30000058 | [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L79) |
| DMA_OPEN | 0x3000005C | [L80](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L80) |
| DMA_LO | 0x30000060 | [L80](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L80) |
| DMA_HI | 0x30000064 | [L80](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L80) |
| DMA_ERASES | 0x30000068 | [L80](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/hal.h#L80) |

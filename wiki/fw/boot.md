# 기동·제어·장애 복구

[FW 홈](README.md) · [레지스터](registers.md) · [HAL과 메일박스](hal.md) · [오류 코드](faults.md)

## 어느 주소 공간인가?

| 접근 | 계산 | 주의할 점 |
|---|---|---|
| 제어기 고정 MMIO | [hal.h 고정 주소](hal.md) | 예를 들어 `SYS_CONF`는 `0x03000004`다. |
| 스택 핀 | `0x03000040 + 0x10 × s` | PIN_OUT 기준이다. PIN_IN은 +4, PIN_HEAT는 +8이다. |
| 채널 링크 | `0x30100000 + (c << 16) + o` | c는 이 제어기에서 0~31 범위다. 실제 채널 수와 제공된 스택 마스크를 먼저 확인한다. |
| 베이스 다이 사이드밴드 | `LINK(c, 0x8010)`에 요청 | 비트 31은 쓰기, 30은 채널 MMIO 선택, 29는 64비트 선택이다. 비트 19~0은 바이트 주소다. |
| 항상 켜진 영역 | 비트 30을 0으로 선택 | `VOLT_OK`는 `0x240`이다. 채널 MMIO의 같은 숫자와 구별한다. |

예를 들어 채널 2의 `RDCFG`를 읽을 때 링크 상태는 `0x30128004`, 요청 포트는 `0x30128010`, 요청 값은 `0x40000330`이다. 요청 전후에 상태 비트 5가 0인지 확인한다. `flash_reg`는 32비트 경로를 사용하며 데이터는 `LINK(c, 0x8008)`, 결과는 상태 비트 10~8로 읽는다. 타임아웃 8은 FW 반환값이다. 쓰기 후 대기가 만료되면 명령이 실행됐을 수 있으므로 부수 효과를 확인한다.

[링크 레지스터 RTL](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv#L3) · [사이드밴드 접근 함수](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/flash.c#L21)

## CMD_FLASH_UP의 순서

아래 시간은 [flash_up 구현](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/flash.c#L35)의 500사이클/µs 가정이다. 공급사의 실물 전원 시퀀스와 클록 조건은 별도로 검토한다.

1. `SYS_CONF[7:4]`로 스택 마스크를 제한한다. 선택한 스택마다 `PIN_OUT = 4 | (s << 8)`로 두 리셋을 걸고 기준 클록을 켠다.
2. 2 µs 뒤 `5 | (s << 8)`로 상시 전원부를 기동한다. 5 µs를 더 기다린다.
3. 채널 `16 × s`의 상시 전원 영역 `VOLT_OK`에 1을 기록한다. `7 | (s << 8)`로 채널을 기동한다. [RTL](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_aon.sv#L153)에서 공급 상실은 이 비트를 지운다.
4. `PIN_IN[0]`의 READY를 최대 300 ms 기다린다. 구성된 각 채널에서 `LINK(c, 0x8004)[18:16] == 1`을 최대 100 ms 기다린다. 사이드밴드 요청 전후 busy 대기는 각각 최대 10 ms다.
5. [BLKCFG.KEEP](registers.md#blkcfg)를 켜고 [BUCC.SSG](registers.md#bucc)를 4, EN을 1로 설정한다. 펌웨어는 기존의 다른 값을 보존한다. 동작 중에는 [flash_ready](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/flash.c#L66)가 재훈련을 최대 1 ms 기다리며 bit 17 단절은 즉시 오류로 보고한다.

## 호스트 메일박스 명령

[box.h](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/box.h)와 [명령 처리기](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/main.c#L39) 기준이다. RAM `0x1001FC00`의 magic `0x31584F42`와 version `0x00010000`을 확인한다. 먼저 done을 저장하고 인자를 쓴 뒤 cmd를 마지막에 쓴다. **cmd가 0으로 바뀌는 시점은 인수 시점이다. 완료는 done의 변경으로 판단한다.** 완료 전 다음 명령으로 덮어쓰지 않는다. result, state와 마지막 fault를 함께 기록한다.

| 명령 | arg[0] | arg[1] | arg[2] | arg[3] |
|---|---|---|---|---|
| 1 PLAY | 테이블 주소 | HBM 창 | 스텝 수, 0이면 stop까지 | 비트 0으로 플래시 관리 활성화 |
| 2 LOAD | 복사 목록 주소 | HBM 창 | 항목 수 | — |
| 3 FLASH_UP | 스택 마스크 | — | — | — |
| 4 WANT | 채널 | 플레인 블록 | — | — |
| 5 RAW | 패킷 목록 주소 | HBM 창 | 항목 수 | — |
| 6 RESET | 제어기 재시작 | — | — | 일반 완료 절차 대신 재기동을 확인 |

## 실패를 분리하는 순서

- **판독 오류**가 `0x4`면 한 전송 단위에서만 나타나도 해당 페이지 전체를 폐기한다. `0x6`이면 RUSER[8:6]과 매핑 변경 여부를 먼저 확인한다. [재시도 반례](../retry.md)
- **링크 단절**이면 새 발행을 중지하고 미완료 명령을 분리한다. bit 17이 유지되면 양단 리셋과 재기동이 필요하다. 기존 작업 재실행은 중복 반영을 먼저 점검한다. [원자성 검증 상태](../trace/V-sys-S31.md)
- **열 또는 READY 하강**은 [IRQ 처리기](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/irq.c#L14)가 기록한다. `box.fault[(n_faults-1)&15]`는 n_faults가 양수일 때 읽는다. DMA 오류 페이지와 코드 큐를 함께 확보한다.
- **정상 종료**는 BUCC.EN을 1에서 0으로 전환하고 BUCSTS.SHST 2와 STAT.SAFE를 확인한다. 저장된 표 사본을 사용한 뒤에는 다음 전원 차단 전에 다시 정상 종료해야 한다. [종료 검증](../trace/V-hbf-stop.md)

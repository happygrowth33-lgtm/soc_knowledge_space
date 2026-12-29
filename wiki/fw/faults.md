# 응답 코드와 인터럽트

[FW 홈](README.md) · [복구 절차](boot.md) · [레지스터](registers.md)

같은 숫자라도 읽기, 쓰기, 사이드밴드와 FW에서 의미가 다르다. info가 비어 있는 행은 정보 비트의 추가 해석이 필요할 수 있다. 아래는 이 프로젝트의 디코더에 맞춘 대응 지침이다.

| 공간 | 코드 | info | 기호 | 권장 대응 | 관련 조건 |
| --- | --- | --- | --- | --- | --- |
| fw | 0x8 | — | FLASH_REG_TIMEOUT | flash_reg의 busy 대기 시간이 초과됐다. 전송 전인지 후인지 구별하고 부수 효과를 확인한다. | [need/sideband](../trace/IP-hbf-sideband.md) |
| read | 0x0 | — | ST_OK | 정상 데이터로 처리한다. | [need/read_status](../trace/IP-hbf-read_status.md) |
| read | 0x1 | — | ST_ADDR | 용량과 퇴역 블록 지도를 확인한다. | [need/bad_blocks](../trace/IP-hbf-bad_blocks.md) |
| read | 0x3 | — | ST_FIELD | 명령 필드와 페이지 경계 초과를 확인한다. | [need/read_sizes](../trace/IP-hbf-read_sizes.md) |
| read | 0x4 | — | ST_UECC | 응답 데이터를 사용하지 않는다. 주소·레벨·매핑 변경을 기록하고 복구와 스텝 재실행을 판단한다. | [nand/N30](../trace/IP-nand-N30.md) |
| read | 0x5 | — | ST_CECC | 정정된 데이터는 유효하다. 누적 오류를 기록하고 리프레시를 검토한다. | [nand/N31](../trace/IP-nand-N31.md) |
| read | 0x6 | — | ST_RETRY | 호스트 재시도 모드에서 반환된 다음 단계와 같은 논리 페이지를 사용한다. 재기록 경합을 먼저 확인한다. | [nand/N29](../trace/IP-nand-N29.md) |
| read | 0x7 | — | ST_ERASED | 기록 여부를 확인한다. 모델 데이터로 간주하지 않는다. | [need/read_status](../trace/IP-hbf-read_status.md) |
| read | 0x8 | 1 | ST_DEAD | 이번 판독으로 블록이 퇴역했다. 퇴역 지도와 예비 블록을 확인한다. | [nand/N35](../trace/IP-nand-N35.md) |
| read | 0x9 | 1 | ST_BLOCKED | 강한 열 제한 상태다. 온도와 복귀 조건부터 확인한다. | [need/heat](../trace/IP-hbf-heat.md) |
| read | 0xa | — | ST_PENDW | 같은 페이지의 쓰기 조각과 완료 상태를 확인한다. | [need/raw](../trace/IP-hbf-raw.md) |
| sb | 0x0 | — | SC_OK | 완료 응답 정상이다. | [need/sideband](../trace/IP-hbf-sideband.md) |
| sb | 0x1 | — | SC_UR | 없는 레지스터 또는 미지원 접근이다. 공간과 오프셋을 확인한다. | [need/sideband](../trace/IP-hbf-sideband.md) |
| sb | 0x4 | — | SC_CA | 대상 채널의 준비·리셋 상태를 확인한다. | [need/sideband](../trace/IP-hbf-sideband.md) |
| sb | 0x6 | — | SC_TIME | 요청자 측 완료 응답 시간 초과다. 링크 상태와 요청 소유권을 확인한다. | [need/sideband](../trace/IP-hbf-sideband.md) |
| write | 0x0 | 0 | C_OK | 완료를 기록한다. | [need/write_answer](../trace/IP-hbf-write_answer.md) |
| write | 0x1 | 0 | C_ADDR | 주소 범위와 퇴역 여부를 확인한다. | [need/bad_blocks](../trace/IP-hbf-bad_blocks.md) |
| write | 0x2 | 0 | C_OVER | 이미 기록된 페이지다. 중복 발행과 블록 세대를 점검한다. | [need/write_order](../trace/IP-hbf-write_order.md) |
| write | 0x3 | 0 | C_FIELD | 잘못된 필드를 점검한다. | [need/write_sizes](../trace/IP-hbf-write_sizes.md) |
| write | 0x4 | 0 | C_LIMIT | 대기 페이지 한도다. 완료를 회수하고 MAXDLU와 WRCFG를 확인한다. | [need/pending](../trace/IP-hbf-pending.md) |
| write | 0x5 | 0 | C_TIME | 조각 수집이 만료됐다. TMR0와 빠진 조각을 확인한다. | [need/collect](../trace/IP-hbf-collect.md) |
| write | 0x6 | 1 | C_SKIP | 선행 페이지 누락이다. 프로그램 순서를 확인한다. | [need/write_order](../trace/IP-hbf-write_order.md) |
| write | 0x6 | 2 | C_PREV | 선행 페이지 프로그램 실패다. 오류 범위를 먼저 확인한다. | [nand/N34](../trace/IP-nand-N34.md) |
| write | 0x7 | 0 | C_PROG | 프로그램 실패와 교체 블록 상태를 기록한다. | [need/program_fail](../trace/IP-hbf-program_fail.md) |
| write | 0x9 | 1 | C_HEAT | 열 제한이 해제되는지 확인한다. | [need/heat](../trace/IP-hbf-heat.md) |
| write | 0xd | 3 | C_STOP | 정상 종료 진행 중이므로 새 작업을 중단한다. | [need/stop](../trace/IP-hbf-stop.md) |

## ISTAT와 IMASK

원인을 먼저 읽고 처리한 비트만 ISTAT에 1로 쓴다. IMASK의 1은 해당 원인에 대한 인터럽트를 허용한다.

| 비트 | 마스크 | 원인 |
| --- | --- | --- |
| 0 | 0x0001 | 이벤트 기록 유실 |
| 1 | 0x0002 | 페이지 유실 |
| 2 | 0x0004 | 프로그램 실패 |
| 3 | 0x0008 | 소거 실패 |
| 4 | 0x0010 | 블록 재기록 요청 |
| 5 | 0x0020 | 블록 퇴역 |
| 6 | 0x0040 | 마지막 예비 블록 |
| 7 | 0x0080 | 열 상태 |
| 8 | 0x0100 | 링크 |
| 9 | 0x0200 | 매핑 표 |
| 10 | 0x0400 | 작업 완료 |
| 11 | 0x0800 | 준비 완료 |
| 12 | 0x1000 | 종료 완료 |
| 13 | 0x2000 | 치명 오류 |
| 14 | 0x4000 | 텔레메트리 스냅샷 |

근거 · [hbf_pkg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_pkg.sv#L14) · [hbf_wr_pkg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_wr_pkg.sv#L9) · [hbf_sbreg_pkg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_sbreg_pkg.sv#L29) · [hbf_log.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_log.sv#L102) · [flash.c](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/flash.c#L21)

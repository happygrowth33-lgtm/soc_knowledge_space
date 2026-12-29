# HBF 채널 MMIO

[FW 홈](README.md) · [오류와 인터럽트](faults.md) · [C 상수](../../include/hbf_regs.h)

주소는 채널 내부 바이트 오프셋이다. 필드 번호는 레지스터 전체를 기준으로 한다. 여러 워드인 경우 상위 필드가 있는 워드도 따로 읽는다. ‘동적’은 고정 리셋값을 정의하지 않았다는 뜻이다. HBF 쪽수가 없는 필드는 프로젝트 정의다.

| 주소 | 레지스터 | B | 접근 | FW 확인 사항 |
| --- | --- | --- | --- | --- |
| 0x000 | [BUCCAP](#buccap) | 8 | RO | 장치 식별과 지원 등급을 먼저 읽는다. |
| 0x008 | [VS](#vs) | 4 | RO | 장치 식별과 지원 등급을 먼저 읽는다. |
| 0x00C | [BUCC](#bucc) | 4 | RW | 지원 MOCS·SSG·WLS를 보존하고 EN 전환을 관리한다. |
| 0x010 | [BUCSTS](#bucsts) | 4 | RO | 준비·중지·고장 상태를 구별한다. 시간 제한을 두고 폴링한다. |
| 0x014 | [BUCR](#bucr) | 4 | RW / WO | 키와 리셋 범위를 함께 검사한다. 진행 중인 명령의 처리를 확인한다. |
| 0x018 | [TMON](#tmon) | 4 | RO / W0C | 온도 이력의 CES는 0으로 지운다. 통상적인 W1C와 다르다. |
| 0x01C | [SMEMSA](#smemsa) | 8 | RO | BUCCAP.SMEMS가 0이면 스크래치패드를 사용하지 않는다. |
| 0x024 | [SMEMSZ](#smemsz) | 16 | RO | BUCCAP.SMEMS가 0이면 스크래치패드를 사용하지 않는다. |
| 0x034 | [FIOSA](#fiosa) | 8 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x03C | [FIOSZ](#fiosz) | 16 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x04C | [SMSZ](#smsz) | 8 | RO | 로그 구조의 크기와 리비전을 확인한 뒤 파싱한다. |
| 0x054 | [VSTSZ](#vstsz) | 8 | RO / RW | 로그 구조의 크기와 리비전을 확인한 뒤 파싱한다. |
| 0x05C | [ESZ](#esz) | 8 | RO | 로그 구조의 크기와 리비전을 확인한 뒤 파싱한다. |
| 0x064 | [ENC](#enc) | 4 | RO | 로그 구조의 크기와 리비전을 확인한 뒤 파싱한다. |
| 0x100 | [TMR0](#tmr0) | 4 | RW | 쓰기 조각 수집 제한 시간이다. 단위를 함께 설정한다. |
| 0x104 | [TMR1](#tmr1) | 4 | RW | 읽기 묶음 대기 시간이다. STAT.RDWAIT를 확인한다. |
| 0x108 | [TMRX](#tmrx) | 56 | RO | 예약 구간이다. 기록하지 않는다. |
| 0x140 | [LOCKOUT](#lockout) | 4 | W1S | 직접 접근을 잠그는 W1S다. 전원 주기 전에는 해제할 수 없다. |
| 0x144 | [MAXPEC](#maxpec) | 4 | RO | 블록 내구 한계와 현재 마모를 구분한다. |
| 0x148 | [AVGPEC](#avgpec) | 4 | RO | 블록 내구 한계와 현재 마모를 구분한다. |
| 0x14C | [REDCAP](#redcap) | 4 | RO | 퇴역 지도와 남은 예비 블록을 함께 확인한다. |
| 0x150 | [TTTEMP](#tttemp) | 4 | RW | 온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다. |
| 0x300 | [VID](#vid) | 4 | RO | 장치 식별과 지원 등급을 먼저 읽는다. |
| 0x304 | [GEO_R1](#geo_r1) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x308 | [GEO_R2](#geo_r2) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x30C | [GEO_R3](#geo_r3) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x310 | [GEO_R4](#geo_r4) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x314 | [GEO_R5](#geo_r5) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x318 | [MAXDLU](#maxdlu) | 4 | RO | 대기 페이지 수와 동시 프로그램·소거 제한을 확인한다. |
| 0x31C | [ZONES](#zones) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x320 | [ZONESZ](#zonesz) | 4 | RO | 용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다. |
| 0x324 | [ADMID](#admid) | 4 | RO | 관리 명령의 식별자와 응답 대상 확인에 사용한다. |
| 0x330 | [RDCFG](#rdcfg) | 4 | RW | 재시도 주체·최대 단계·정정 경고를 설정한 뒤 STAT.RDWAIT가 해제됐는지 확인한다. |
| 0x334 | [BLKCFG](#blkcfg) | 4 | RW | 재기록 중 기존 복사본 유지와 유실 한계를 설정한다. |
| 0x338 | [RDLIM](#rdlim) | 4 | RW | 읽기 횟수 경고와 리프레시 기준을 확인한다. |
| 0x33C | [WRCFG](#wrcfg) | 4 | RW | 대기 페이지 수와 동시 프로그램·소거 제한을 확인한다. |
| 0x340 | [THCFG](#thcfg) | 4 | RW | 온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다. |
| 0x344 | [THPER](#thper) | 4 | RW | 온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다. |
| 0x348 | [THGAP](#thgap) | 4 | RW | 온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다. |
| 0x350 | [STAT](#stat) | 4 | RO | 준비·중지·고장 상태를 구별한다. 시간 제한을 두고 폴링한다. |
| 0x354 | [TEMP](#temp) | 4 | RO | 온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다. |
| 0x358 | [COPY](#copy) | 4 | RO | 저장한 매핑 표의 최신 사본 번호를 확인한다. |
| 0x35C | [JOB](#job) | 4 | RO | 작업 상태와 대상 영역 비트맵을 구분한다. |
| 0x360 | [PECNOW](#pecnow) | 4 | RO | 블록 내구 한계와 현재 마모를 구분한다. |
| 0x364 | [BLOCKS](#blocks) | 4 | RO | 퇴역 지도와 남은 예비 블록을 함께 확인한다. |
| 0x368 | [SPARE](#spare) | 4 | RO | 퇴역 지도와 남은 예비 블록을 함께 확인한다. |
| 0x370 | [ISTAT](#istat) | 4 | W1C | 원인을 저장한 뒤 처리한 비트만 ISTAT에 쓴다. IMASK에서 1은 인터럽트 허용이다. |
| 0x374 | [IMASK](#imask) | 4 | RW | 원인을 저장한 뒤 처리한 비트만 ISTAT에 쓴다. IMASK에서 1은 인터럽트 허용이다. |
| 0x378 | [LOGKIND](#logkind) | 4 | RW | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x37C | [CTRL](#ctrl) | 4 | WO | 명령성 WO 비트다. CLEAR와 RELEASE를 합치지 않는다. |
| 0x380 | [NERR](#nerr) | 4 | RO | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x384 | [NLINK](#nlink) | 4 | RO | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x388 | [NSNAP](#nsnap) | 4 | RO | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x38C | [NLOST](#nlost) | 4 | RO | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x390 | [TIME](#time) | 4 | RO | 오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다. |
| 0x394 | [JOBZ](#jobz) | 4 | RW | 작업 상태와 대상 영역 비트맵을 구분한다. |
| 0x3F8 | [SCRATCH](#scratch) | 4 | RW | 호스트 보관용 값이다. 스크래치패드 용량과 구별한다. |

## BUCCAP

`0x000` · 8 B · [L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L23) · [NAND-BW-03](../trace/IP-NAND-BW-03.md) / [NAND-BW-04](../trace/IP-NAND-BW-04.md) / [UCIE-DISC](../trace/IP-UCIE-DISC.md) / [UCIE-TOP](../trace/IP-UCIE-TOP.md) / [need/geometry](../trace/IP-hbf-geometry.md) / [need/grades](../trace/IP-hbf-grades.md)

장치 식별과 지원 등급을 먼저 읽는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 43:40 | NCDU | RO | 0x2 | 69 | core dies per channel, power of 2: 4 |
| 39:36 | NCBB | RO | 0x1 | 70 | 2 page buffers per bank |
| 35:32 | MOCS | RO | 0x7 | 70 | 256 commands under way: the link hands on 64 reads of each port at a time, the others wait; writes: see MAXDLU |
| 31:24 | TO | RO | 0x1 | 70 | longest wait for RDY in 500 ms; a stop ends a running Secure Erase early |
| 23:16 | SSG | RO | 0x7 | 70 | speed grades 1, 2 and 3 |
| 9:8 | BCS | RO | 0x3 | 70 | bursts for reads and writes |
| 7:6 | WLS | RO | 0x3 | 71 | wear levelling by the base die or by the host |
| 5 | SECS | RO | 0x0 | 71 | no security functions |
| 4 | SMEMS | RO | 0x0 | 71 | no scratchpad |
| 3:0 | VER | RO | 0x1 | 71 | version of this structure |

## VS

`0x008` · 4 B · [L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L35) · [need/geometry](../trace/IP-hbf-geometry.md) / [need/grades](../trace/IP-hbf-grades.md)

장치 식별과 지원 등급을 먼저 읽는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | MJR | RO | 0x0 | 71 | version 0.7 |
| 15:0 | MNR | RO | 0x7 | 71 | — |

## BUCC

`0x00C` · 4 B · [L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L39) · [NAND-BW-03](../trace/IP-NAND-BW-03.md) / [NAND-BW-04](../trace/IP-NAND-BW-04.md) / [need/grades](../trace/IP-hbf-grades.md) / [need/mmio](../trace/IP-hbf-mmio.md) / [need/stop](../trace/IP-hbf-stop.md)

지원 MOCS·SSG·WLS를 보존하고 EN 전환을 관리한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 27:24 | MOCS | RW | 0x7 | 71 | commands under way; kept for the host, sets no limit here |
| 23:16 | SSG | RW | 0x4 | 72 | speed grade: turns times into cycles of the channel clock |
| 7:6 | WLS | RW | 0x1 | 72 | 01 wear levelling by the base die, 10 by the host |
| 0 | EN | RW | 0x0 | 72 | 1: flash commands are taken. 1 -> 0: orderly stop, the tables are saved. What a stop has saved serves for one start: before the power goes again, write 1 and then 0, also if nothing was read or written (STAT.SAFE) |

## BUCSTS

`0x010` · 4 B · [L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L46) · [UCIE-CSR](../trace/IP-UCIE-CSR.md) / [UCIE-GATE](../trace/IP-UCIE-GATE.md) / [UCIE-SBINIT](../trace/IP-UCIE-SBINIT.md) / [need/heat](../trace/IP-hbf-heat.md) / [need/power_up](../trace/IP-hbf-power_up.md) / [need/stop](../trace/IP-hbf-stop.md)

준비·중지·고장 상태를 구별한다. 시간 제한을 두고 폴링한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 3:2 | SHST | RO | 0x0 | 72 | stop: 0 none, 1 under way, 2 done |
| 1 | BUCFS | RO | 동적 | 72 | the core dies do not answer |
| 0 | RDY | RO | 동적 | 72 | core dies and tables are ready, no stop, no severe throttling |

## BUCR

`0x014` · 4 B · [L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L51) · [UCIE-CSR](../trace/IP-UCIE-CSR.md) / [UCIE-GATE](../trace/IP-UCIE-GATE.md) / [need/soft_reset](../trace/IP-hbf-soft_reset.md) / [ucie/1064](../trace/IP-ucie-1064.md)

키와 리셋 범위를 함께 검사한다. 진행 중인 명령의 처리를 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:8 | BUCRC | WO | 0x0 | 73 | 0x484246 starts the reset |
| 1:0 | UCRST | RW | 0x0 | 73 | 00 PHY and adapter, 01 and AXI over UCIe, 10 channel |

## TMON

`0x018` · 4 B · [L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L55) · [NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) / [NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) / [need/cattrip](../trace/IP-hbf-cattrip.md)

온도 이력의 CES는 0으로 지운다. 통상적인 W1C와 다르다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 1 | LTMS | RO | 0x0 | 73 | light throttling now; writes have no effect |
| 0 | CES | W0C | 동적 | 73 | CATTRIP was high since power-up; write 0 to clear |

## SMEMSA

`0x01C` · 8 B · [L59](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L59) · [need/scratchpad](../trace/IP-hbf-scratchpad.md)

BUCCAP.SMEMS가 0이면 스크래치패드를 사용하지 않는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 63:6 | SMEMSA | RO | 0x0 | 73 | no scratchpad |

## SMEMSZ

`0x024` · 16 B · [L60](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L60) · [need/scratchpad](../trace/IP-hbf-scratchpad.md)

BUCCAP.SMEMS가 0이면 스크래치패드를 사용하지 않는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 127:0 | SMEMSZA | RO | 0x0 | 73 | no scratchpad |

## FIOSA

`0x034` · 8 B · [L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L61) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 63:12 | FIOSA | RO | 0x0 | 74 | flash starts at address 0 |

## FIOSZ

`0x03C` · 16 B · [L62](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L62) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 127:96 | FIOSZA4 | RO | 동적 | 74 | quarter of the channel in 4 KiB; every port reaches the whole channel |
| 95:64 | FIOSZA3 | RO | 동적 | 74 | — |
| 63:32 | FIOSZA2 | RO | 동적 | 74 | — |
| 31:0 | FIOSZA1 | RO | 동적 | 74 | — |

## SMSZ

`0x04C` · 8 B · [L68](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L68) · [need/admin_log](../trace/IP-hbf-admin_log.md)

로그 구조의 크기와 리비전을 확인한 뒤 파싱한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 63:32 | SIZE | RO | 0x80 | 74 | bytes of the smart log |
| 15:0 | REV | RO | 0x1 | 74 | its format |

## VSTSZ

`0x054` · 8 B · [L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L72) · [need/admin_log](../trace/IP-hbf-admin_log.md)

로그 구조의 크기와 리비전을 확인한 뒤 파싱한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 63:40 | SIZE | RO | 0x40 | 75 | bytes of a telemetry snapshot |
| 39:32 | COUNT | RO | 0x10 | 75 | snapshots kept |
| 31:18 | VALUE | RW | 0x1 | 75 | time between two snapshots, 0: none |
| 17:16 | UNIT | RW | 0x1 | 75 | 0 seconds, 1 minutes, 2 hours |
| 15:0 | REV | RO | 0x1 | 75 | format |

## ESZ

`0x05C` · 8 B · [L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L79) · [need/admin_log](../trace/IP-hbf-admin_log.md)

로그 구조의 크기와 리비전을 확인한 뒤 파싱한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 63:48 | UCIE_SIZE | RO | 0x10 | 75 | bytes of an entry of the UCIe error log |
| 47:32 | HBF_SIZE | RO | 0x10 | 75 | bytes of an entry of the HBF error log |
| 31:16 | UCIE_REV | RO | 0x1 | 75 | — |
| 15:0 | HBF_REV | RO | 0x1 | 75 | — |

## ENC

`0x064` · 4 B · [L85](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L85) · [need/admin_log](../trace/IP-hbf-admin_log.md)

로그 구조의 크기와 리비전을 확인한 뒤 파싱한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | UCIE | RO | 0x20 | 75 | entries of the UCIe error log |
| 15:0 | HBF | RO | 0x40 | 75 | entries of the HBF error log |

## TMR0

`0x100` · 4 B · [L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L89) · [need/collect](../trace/IP-hbf-collect.md)

쓰기 조각 수집 제한 시간이다. 단위를 함께 설정한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:8 | VALUE | RW | 0x3e8 | 75 | time limit for the 64 parts of a 4 KiB write, 0: none. Counted in steps of 1,024 cycles, rounded up; at most 2^32 - 1 of them, 73 minutes at 1 GHz |
| 7:0 | UNIT | RW | 0x1 | 76 | 0 ns, 1 us, 2 ms, 3 s, 4 min, 5 h |

## TMR1

`0x104` · 4 B · [L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L94) · [need/batch](../trace/IP-hbf-batch.md)

읽기 묶음 대기 시간이다. STAT.RDWAIT를 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:8 | VALUE | RW | 0x0 | 75 | regular reads may wait so long for each other; at most 65,535 cycles |
| 7:0 | UNIT | RW | 0x0 | 76 | as TMR0 |

## TMRX

`0x108` · 56 B · [L98](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L98) · [need/mmio](../trace/IP-hbf-mmio.md)

예약 구간이다. 기록하지 않는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 447:0 | RSVD | RO | 0x0 | 75 | timers 2 to 15 are not used |

## LOCKOUT

`0x140` · 4 B · [L99](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L99) · [need/test_ports](../trace/IP-hbf-test_ports.md) / [sys/S16](../trace/IP-sys-S16.md)

직접 접근을 잠그는 W1S다. 전원 주기 전에는 해제할 수 없다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 0 | LOCK | W1S | 동적 | 76 | write 1: the direct access port is dead until power goes (l. 3766) |

## MAXPEC

`0x144` · 4 B · [L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L102) · [NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) / [nand/N38](../trace/IP-nand-N38.md) / [need/wear](../trace/IP-hbf-wear.md)

블록 내구 한계와 현재 마모를 구분한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | PEC | RO | 동적 | 76 | rated erase cycles of a block (l. 4621) |

## AVGPEC

`0x148` · 4 B · [L103](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L103) · [NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) / [nand/N38](../trace/IP-nand-N38.md) / [need/wear](../trace/IP-hbf-wear.md)

블록 내구 한계와 현재 마모를 구분한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | PEC | RO | 동적 | 76 | average erase cycles of all blocks in use |

## REDCAP

`0x14C` · 4 B · [L104](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L104) · [nand/N35](../trace/IP-nand-N35.md) / [nand/N36](../trace/IP-nand-N36.md) / [need/bad_blocks](../trace/IP-hbf-bad_blocks.md)

퇴역 지도와 남은 예비 블록을 함께 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 0 | REDUCED | RO | 동적 | 76 | blocks have been retired: read the bitmap (ADMIN 0x0A). It is kept in the flash; if the stack may be without power for so long that the flash forgets (STAT.START = 5), keep a list of your own |

## TTTEMP

`0x150` · 4 B · [L108](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L108) · [need/heat](../trace/IP-hbf-heat.md) / [sys/S09](../trace/IP-sys-S09.md) / [sys/S11](../trace/IP-sys-S11.md)

온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 23 | SEV_EN | RW | 0x1 | 76 | severe throttling on |
| 22:16 | STT | RW | 0x50 | 76 | 60 C + n/2: 100 C |
| 15 | LIGHT_EN | RW | 0x1 | 77 | light throttling on |
| 14:8 | LTT | RW | 0x30 | 77 | 84 C |
| 6:0 | RTT | RW | 0x28 | 77 | 80 C |

## VID

`0x300` · 4 B · [L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L116) · [NAND-ONFI-01](../trace/IP-NAND-ONFI-01.md) / [NAND-REF-02](../trace/IP-NAND-REF-02.md) / [need/geometry](../trace/IP-hbf-geometry.md) / [need/grades](../trace/IP-hbf-grades.md)

장치 식별과 지원 등급을 먼저 읽는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | MARK | RO | 0x4246 | 설계 | these registers are there |
| 15:0 | REV | RO | 0x1 | 설계 | their version |

## GEO_R1

`0x304` · 4 B · [L120](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L120) · [NAND-BW-04](../trace/IP-NAND-BW-04.md) / [NAND-ECC-01](../trace/IP-NAND-ECC-01.md) / [NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) / [NAND-ONFI-01](../trace/IP-NAND-ONFI-01.md) / [NAND-REF-01](../trace/IP-NAND-REF-01.md) / [NAND-REF-02](../trace/IP-NAND-REF-02.md) / [NAND-REF-05](../trace/IP-NAND-REF-05.md) / [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | DIES | RO | 동적 | 62 | core dies (address calculation of 5.7) |

## GEO_R2

`0x308` · 4 B · [L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L121) · [NAND-ONFI-01](../trace/IP-NAND-ONFI-01.md) / [NAND-REF-05](../trace/IP-NAND-REF-05.md) / [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | BANKS | RO | 동적 | 62 | banks (planes) of a die |

## GEO_R3

`0x30C` · 4 B · [L122](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L122) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | PAGES | RO | 동적 | 63 | pages of a block |

## GEO_R4

`0x310` · 4 B · [L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L123) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | PIECES | RO | 0x40 | 63 | 64-byte pieces of a page |

## GEO_R5

`0x314` · 4 B · [L124](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L124) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | STRIPE | RO | 동적 | 63 | pages from one page of a block to the next |

## MAXDLU

`0x318` · 4 B · [L125](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L125) · [NAND-BW-02](../trace/IP-NAND-BW-02.md) / [need/collect](../trace/IP-hbf-collect.md) / [need/pending](../trace/IP-hbf-pending.md)

대기 페이지 수와 동시 프로그램·소거 제한을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | UNITS | RO | 0x40 | 121 | 4 KiB writes that may be under way in the channel, with 992 write commands at most: 15 pages if they are sent as single 64-byte writes. One more gets 0x4 |

## ZONES

`0x31C` · 4 B · [L127](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L127) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | COUNT | RO | 동적 | 117 | zones of the channel |

## ZONESZ

`0x320` · 4 B · [L128](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L128) · [nand/N19](../trace/IP-nand-N19.md) / [need/geometry](../trace/IP-hbf-geometry.md)

용량과 주소 계산 기준을 읽는다. 포트별 값과 전체 주소 범위를 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | PAGES | RO | 동적 | 117 | 4 KiB pages of a zone |

## ADMID

`0x324` · 4 B · [L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L129) · [need/admin_reg](../trace/IP-hbf-admin_reg.md)

관리 명령의 식별자와 응답 대상 확인에 사용한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 13:0 | ID | RO | 동적 | 42 | keep this AXI ID for ADMIN commands: one with another ID may wait until the flash commands of its port are answered, also if none of them has its ID |

## RDCFG

`0x330` · 4 B · [L133](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L133) · [NAND-ECC-02](../trace/IP-NAND-ECC-02.md) / [NAND-ECC-03](../trace/IP-NAND-ECC-03.md) / [NAND-ECC-04](../trace/IP-NAND-ECC-04.md) / [nand/N29](../trace/IP-nand-N29.md) / [nand/N30](../trace/IP-nand-N30.md) / [need/retry](../trace/IP-hbf-retry.md)

재시도 주체·최대 단계·정정 경고를 설정한 뒤 STAT.RDWAIT가 해제됐는지 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 10:8 | CECC_THR | RW | 0x5 | 설계 | so many corrected bits in 64 bytes: advise a refresh; 7: never |
| 6:4 | MAX_LVL | RW | 0x3 | 설계 | last read-retry stage |
| 0 | RETRY_HOST | RW | 0x0 | 설계 | 1: the host repeats a failed read (0x6), 0: the base die. In both cases: if one beat of a page says 0x4, throw the whole page away |

## BLKCFG

`0x334` · 4 B · [L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L139) · [NAND-ECC-03](../trace/IP-NAND-ECC-03.md) / [nand/N30](../trace/IP-nand-N30.md) / [need/raw](../trace/IP-hbf-raw.md)

재기록 중 기존 복사본 유지와 유실 한계를 설정한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 5:4 | LOST_LIMIT | RW | 0x2 | 설계 | a block with so many lost pages gets another physical block when page 0 is written next; 0: never |
| 0 | KEEP | RW | 0x0 | 설계 | 1: a block can be read while the same contents are written again (refresh): they go to another physical block, also with BUCC.WLS = 10. The rewrite has to go on to the last page, or be ended with CTRL.RELEASE. With new contents take care: when it starts again at page 0, all pages behind show the contents from before the rewrite once more, also those that were answered as written. Read first what is still needed |

## RDLIM

`0x338` · 4 B · [L146](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L146) · [NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) / [nand/N39](../trace/IP-nand-N39.md) / [need/read_count](../trace/IP-hbf-read_count.md)

읽기 횟수 경고와 리프레시 기준을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 19:0 | READS | RW | 0x7a120 | 설계 | more reads of a block than this: refresh it |

## WRCFG

`0x33C` · 4 B · [L147](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L147) · [NAND-BW-02](../trace/IP-NAND-BW-02.md) / [NAND-ONFI-04](../trace/IP-NAND-ONFI-04.md) / [need/collect](../trace/IP-hbf-collect.md) / [need/pending](../trace/IP-hbf-pending.md)

대기 페이지 수와 동시 프로그램·소거 제한을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 23:16 | MAX_ERASE | RW | 0x10 | 설계 | planes that may erase at a time |
| 15:8 | MAX_PROG | RW | 0x80 | 설계 | planes that may program at a time |
| 7:0 | MAX_UNITS | RW | 0x40 | 설계 | 4 KiB writes that may be under way, 1 to 64 |

## THCFG

`0x340` · 4 B · [L152](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L152) · [NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) / [UCIE-POWER](../trace/IP-UCIE-POWER.md) / [need/heat](../trace/IP-hbf-heat.md) / [sys/S09](../trace/IP-sys-S09.md) / [sys/S11](../trace/IP-sys-S11.md)

온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 23:16 | PROP | RW | 0xad | 설계 | proportional part: share per 0.5 C, 1/1024 |
| 15:8 | STEP | RW | 0x80 | 설계 | integral part: share per 0.5 C and period, 1/65536 |
| 7:0 | SHUT | RW | 0xd2 | 설계 | shutdown at this temperature, 0.5 C from 0 C; 0: never |

## THPER

`0x344` · 4 B · [L157](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L157) · [NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) / [need/heat](../trace/IP-hbf-heat.md) / [sys/S09](../trace/IP-sys-S09.md) / [sys/S11](../trace/IP-sys-S11.md)

온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 23:0 | PERIOD | RW | 0x186a0 | 설계 | cycles between two steps of the temperature control. A step takes 40: with less than that one follows right behind the other |

## THGAP

`0x348` · 4 B · [L159](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L159) · [NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) / [need/heat](../trace/IP-hbf-heat.md) / [sys/S09](../trace/IP-sys-S09.md) / [sys/S11](../trace/IP-sys-S11.md)

온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | MAX | RW | 0x800 | 설계 | largest gap between two senses in light throttling, cycles |
| 15:0 | MIN | RW | 0x15 | 설계 | gap at full rate |

## STAT

`0x350` · 4 B · [L163](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L163) · [NAND-ECC-03](../trace/IP-NAND-ECC-03.md) / [NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) / [NAND-ONFI-04](../trace/IP-NAND-ONFI-04.md) / [need/heat](../trace/IP-hbf-heat.md) / [need/power_up](../trace/IP-hbf-power_up.md) / [need/stop](../trace/IP-hbf-stop.md)

준비·중지·고장 상태를 구별한다. 시간 제한을 두고 폴링한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 19 | DEAD_LOG | RO | 동적 | 설계 | the log did not answer |
| 18 | DEAD_BLK | RO | 동적 | 설계 | the block management did not answer |
| 17 | DEAD_AON | RO | 동적 | 설계 | the always-on registers did not answer |
| 16 | RESET | RO | 동적 | 설계 | a reset has been asked for with BUCR |
| 13 | SAFE | RO | 동적 | 설계 | the contents would survive a loss of power now: a stop has saved the tables |
| 12:10 | START | RO | 동적 | 설계 | last start: 0 not finished, 1 new device, 2 tables loaded, data lost, 3 tables loaded, data kept, 4 without loss of power, 5 no copy could be read, tables made new: bad and retired blocks and wear counts are forgotten, too, the host has to use its own list |
| 9:8 | SHST | RO | 동적 | 설계 | as BUCSTS |
| 7 | RDWAIT | RO | 동적 | 설계 | new values of RDCFG or TMR1 wait until no flash command is under way |
| 6 | STOP | RO | 동적 | 설계 | a stop is wanted |
| 5 | SHUTDOWN | RO | 동적 | 설계 | too hot, link goes down |
| 4 | SEVERE | RO | 동적 | 설계 | severe throttling |
| 3 | LIGHT | RO | 동적 | 설계 | light throttling |
| 2 | FATAL | RO | 동적 | 설계 | as BUCSTS.BUCFS |
| 1 | EN | RO | 동적 | 설계 | as BUCC.EN |
| 0 | RUN | RO | 동적 | 설계 | core dies and tables are ready |

## TEMP

`0x354` · 4 B · [L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L182) · [NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) / [NAND-REF-03](../trace/IP-NAND-REF-03.md) / [UCIE-POWER](../trace/IP-UCIE-POWER.md) / [UCIE-RECAL](../trace/IP-UCIE-RECAL.md) / [need/heat](../trace/IP-hbf-heat.md) / [sys/S09](../trace/IP-sys-S09.md) / [sys/S11](../trace/IP-sys-S11.md)

온도 상태와 제한율을 점검한다. 임곗값 변경은 시스템 열 조건을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | SHARE | RO | 동적 | 설계 | share of the full rate that is allowed, 65535: all |
| 7:0 | TJ | RO | 동적 | 설계 | 0.5 C from 0 C: lowest flash die, 2 to 3 mm behind the edge at the compute die |

## COPY

`0x358` · 4 B · [L186](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L186) · [NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) / [nand/N18](../trace/IP-nand-N18.md) / [need/stop](../trace/IP-hbf-stop.md)

저장한 매핑 표의 최신 사본 번호를 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | NUMBER | RO | 동적 | 설계 | newest saved copy of the tables |

## JOB

`0x35C` · 4 B · [L187](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L187) · [need/admin_erase](../trace/IP-hbf-admin_erase.md) / [need/zones](../trace/IP-hbf-zones.md)

작업 상태와 대상 영역 비트맵을 구분한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31 | ERASE | RO | 동적 | 설계 | a Secure Erase runs. With CT 00 or 01 it takes the whole channel, whichever port asked |
| 30 | REMAP | RO | 동적 | 설계 | a zone remapping runs; flash reads wait until it is over, also those of other zones |
| 29:28 | SE | RO | 동적 | 설계 | last Secure Erase since power-up (its answer 0x0 only says that it has begun): 0 there was none, 1 runs, 2 all blocks erased, 3 not all of them: a block failed, or a stop or reset came in between |
| 27:26 | CJ | RO | 0x0 | 설계 | last job started with CTRL: 0 none, 1 runs, 2 done, 3 failed, or refused: another job runs, or CLEAR and RELEASE in one write |
| 15:0 | LEFT | RO | 동적 | 설계 | blocks still to erase |

## PECNOW

`0x360` · 4 B · [L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L196) · [NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) / [nand/N38](../trace/IP-nand-N38.md) / [need/wear](../trace/IP-hbf-wear.md)

블록 내구 한계와 현재 마모를 구분한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 15:0 | PEC | RO | 동적 | 76 | most erase cycles any block has had |

## BLOCKS

`0x364` · 4 B · [L197](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L197) · [NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) / [nand/N35](../trace/IP-nand-N35.md) / [nand/N36](../trace/IP-nand-N36.md) / [need/bad_blocks](../trace/IP-hbf-bad_blocks.md)

퇴역 지도와 남은 예비 블록을 함께 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:16 | BAD | RO | 동적 | 설계 | physical blocks out of use |
| 15:0 | RETIRED | RO | 동적 | 설계 | blocks of the host without a physical one |

## SPARE

`0x368` · 4 B · [L201](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L201) · [NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) / [nand/N35](../trace/IP-nand-N35.md) / [nand/N36](../trace/IP-nand-N36.md) / [need/bad_blocks](../trace/IP-hbf-bad_blocks.md)

퇴역 지도와 남은 예비 블록을 함께 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 2:0 | MIN | RO | 동적 | 설계 | spare blocks of the plane that has the fewest, 7: or more |

## ISTAT

`0x370` · 4 B · [L202](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L202) · [NAND-ECC-04](../trace/IP-NAND-ECC-04.md) / [NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) / [NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) / [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [UCIE-POWER](../trace/IP-UCIE-POWER.md) / [need/irq](../trace/IP-hbf-irq.md)

원인을 저장한 뒤 처리한 비트만 ISTAT에 쓴다. IMASK에서 1은 인터럽트 허용이다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 14:0 | CAUSE | W1C | 동적 | 설계 | see the causes of the interrupt |

## IMASK

`0x374` · 4 B · [L203](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L203) · [NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) / [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [need/irq](../trace/IP-hbf-irq.md)

원인을 저장한 뒤 처리한 비트만 ISTAT에 쓴다. IMASK에서 1은 인터럽트 허용이다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 14:0 | CAUSE | RW | 0x0 | 설계 | 1: this cause raises the interrupt |

## LOGKIND

`0x378` · 4 B · [L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L204) · [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 10:0 | KIND | RW | 0x6ee | 설계 | which events go into the HBF error log |

## CTRL

`0x37C` · 4 B · [L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L205) · [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/refresh](../trace/IP-hbf-refresh.md)

명령성 WO 비트다. CLEAR와 RELEASE를 합치지 않는다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 3 | RELEASE | WO | 0x0 | 설계 | write 1: end unfinished rewrites (KEEP) in the zones of JOBZ, free the old blocks. Not together with CLEAR |
| 2 | CLEAR | WO | 0x0 | 설계 | write 1: forget the lost pages of the zones of JOBZ. Not together with RELEASE; JOB.CJ tells how it went |
| 1 | FORGET | WO | 0x0 | 설계 | write 1: clear the refresh map |
| 0 | SNAP | WO | 0x0 | 설계 | write 1: take a telemetry snapshot |

## NERR

`0x380` · 4 B · [L211](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L211) · [NAND-ECC-04](../trace/IP-NAND-ECC-04.md) / [UCIE-AOUERR](../trace/IP-UCIE-AOUERR.md) / [UCIE-BER](../trace/IP-UCIE-BER.md) / [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [UCIE-LOSS](../trace/IP-UCIE-LOSS.md) / [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | NUMBER | RO | 동적 | 설계 | newest entry of the HBF error log, 0: none. An entry for a page that was read names no physical block: its field is 0, which is also the number of a real one |

## NLINK

`0x384` · 4 B · [L213](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L213) · [UCIE-GOLD](../trace/IP-UCIE-GOLD.md) / [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [UCIE-LOSS](../trace/IP-UCIE-LOSS.md) / [UCIE-PARITY](../trace/IP-UCIE-PARITY.md) / [UCIE-RECAL](../trace/IP-UCIE-RECAL.md) / [UCIE-STATE](../trace/IP-UCIE-STATE.md) / [UCIE-TRAIN](../trace/IP-UCIE-TRAIN.md) / [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | NUMBER | RO | 동적 | 설계 | newest entry of the UCIe error log |

## NSNAP

`0x388` · 4 B · [L214](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L214) · [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | NUMBER | RO | 동적 | 설계 | newest telemetry snapshot |

## NLOST

`0x38C` · 4 B · [L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L215) · [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | NUMBER | RO | 동적 | 설계 | events that could not be written down |

## TIME

`0x390` · 4 B · [L217](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L217) · [UCIE-LOG](../trace/IP-UCIE-LOG.md) / [need/admin_log](../trace/IP-hbf-admin_log.md) / [need/admin_ucie](../trace/IP-hbf-admin_ucie.md)

오류 로그와 텔레메트리 번호를 읽고 기록 유실과 시간 순환을 확인한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | US | RO | 동적 | 설계 | microseconds since power-up, low half |

## JOBZ

`0x394` · 4 B · [L216](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L216) · [need/admin_erase](../trace/IP-hbf-admin_erase.md) / [need/zones](../trace/IP-hbf-zones.md)

작업 상태와 대상 영역 비트맵을 구분한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | ZONES | RW | 0x0 | 설계 | zones for the jobs of CTRL, one bit each |

## SCRATCH

`0x3F8` · 4 B · [L218](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/gen_csr.py#L218) · [need/mmio](../trace/IP-hbf-mmio.md)

호스트 보관용 값이다. 스크래치패드 용량과 구별한다.

| 비트 | 필드 | 접근 | 리셋 | HBF 쪽 | 설계 노트 |
| --- | --- | --- | --- | --- | --- |
| 31:0 | DATA | RW | 0x0 | 설계 | for the host, no effect |

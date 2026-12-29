# 요구사항 추적표

[Micro Architecture Planning](../microarchitecture/index.md)

[홈](../../README.md) · [아키텍처](../ARD.md) · [판정 기준](../method.md) · [배치·배선](pnr.md)

고정 검토본 · 200건 · blocked 8 · deferred 7 · gap 135 · pass 49 · pass (모델) 1

[신규 제안](proposals.md) · 62건 · 시험 예정 33 · 조건부 9 · 차단 20 · [NAND 후보](profiles.md) · [UCIe 3.0 절별 색인](UCIe.md)

‘관찰’은 후속 시험이 있는 항목이다. 신규 조건의 검증과 배선은 과거 판정을 승계하지 않는다.

| ARD | SoC | 서브시스템 | 검증 상태 |
| --- | --- | --- | --- |
| [ARD-01](ARD-01.md) | [스택 대역폭과 호스트 I/O](SOC-01.md) | 3 | 16건 · blocked 1 · deferred 1 · gap 11 · pass 3 |
| [ARD-02](ARD-02.md) | [다이 간 상호운용](SOC-02.md) | 2 | 20건 · blocked 2 · deferred 1 · gap 9 · pass 8 |
| [ARD-03](ARD-03.md) | [NAND 데이터 무결성과 복구](SOC-03.md) | 5 | 55건 · blocked 2 · gap 26 · pass 27 |
| [ARD-04](ARD-04.md) | [NPU 실행과 메모리 시스템](SOC-04.md) | 3 | 23건 · blocked 1 · gap 21 · pass (모델) 1 |
| [ARD-05](ARD-05.md) | [적층, TSV와 물리 통합](SOC-05.md) | 3 | 36건 · deferred 1 · gap 32 · pass 3 |
| [ARD-06](ARD-06.md) | [기동, 운영, 시험과 출하](SOC-06.md) | 5 | 50건 · blocked 2 · deferred 4 · gap 36 · pass 8 |
| [ARD-07](ARD-07.md) | [교체 가능한 NAND 모델과 장치 식별](SOC-07.md) | 2 | 9건 · 시험 예정 5 · 조건부 1 · 차단 3 |
| [ARD-08](ARD-08.md) | [HBF용 NAND의 공급량과 수명](SOC-08.md) | 3 | 12건 · 시험 예정 7 · 조건부 1 · 차단 4 |
| [ARD-09](ARD-09.md) | [HBF 전송과 UCIe 3.0 데이터 무결성](SOC-09.md) | 4 | 22건 · 시험 예정 14 · 조건부 3 · 차단 5 |
| [ARD-10](ARD-10.md) | [UCIe 물리 링크와 운영·준수 시험](SOC-10.md) | 4 | 19건 · 시험 예정 7 · 조건부 4 · 차단 8 |

## [채널과 자원](SS-IO.md) · [SOC-01](SOC-01.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/channels](IP-hbf-channels.md) | 독립 클록으로 동작하는 16개 채널 | full | [gap](V-hbf-channels.md) | [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md) |
| [need/rate](IP-hbf-rate.md) | 스택당 3.072 TB/s 읽기 대역폭 | full | [gap](V-hbf-rate.md) | [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md) |
| [need/grades](IP-hbf-grades.md) | 속도 등급과 채널별 AXI 포트 | partial | [gap](V-hbf-grades.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/geometry](IP-hbf-geometry.md) | 다이·플레인·페이지 구성 정보 | full | [gap](V-hbf-geometry.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/scratchpad](IP-hbf-scratchpad.md) | 베이스 다이의 스크래치패드 | deferred | [deferred](V-hbf-scratchpad.md) | [optional · 별도 판정](PNR-optional.md) |

## [호스트 읽기](SS-READ.md) · [SOC-01](SOC-01.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_sizes](IP-hbf-read_sizes.md) | 64 B 단위의 페이지 내 읽기 | full | [pass](V-hbf-read_sizes.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/read_order](IP-hbf-read_order.md) | 동일 ID의 읽기 응답 순서 | partial | [gap](V-hbf-read_order.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/batch](IP-hbf-batch.md) | 같은 페이지의 읽기 묶음 | partial | [gap](V-hbf-batch.md) | [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) / [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |

## [호스트 쓰기](SS-WRITE.md) · [SOC-01](SOC-01.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/write_sizes](IP-hbf-write_sizes.md) | 64 B 조각을 모아 4 KiB 쓰기 | partial | [gap](V-hbf-write_sizes.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/collect](IP-hbf-collect.md) | 쓰기 조각 수집과 시간 제한 | full | [pass](V-hbf-collect.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/pending](IP-hbf-pending.md) | 보류할 수 있는 쓰기 수 | full | [gap](V-hbf-pending.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/write_order](IP-hbf-write_order.md) | 블록 내 페이지 쓰기 순서 | partial | [gap](V-hbf-write_order.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/program_fail](IP-hbf-program_fail.md) | 프로그램 실패 후 복구 | full | [pass](V-hbf-program_fail.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/write_answer](IP-hbf-write_answer.md) | 플래시 저장 후 쓰기 응답 | full | [gap](V-hbf-write_answer.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |

## [UCIe 어댑터와 PHY](SS-ADAPTER.md) · [SOC-02](SOC-02.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/ucie](IP-hbf-ucie.md) | AXI 전송과 UCIe CRC·재시도 | partial | [blocked](V-hbf-ucie.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [ucie/971](IP-ucie-971.md) | 양단 단절 보고와 복구 | full | [pass](V-ucie-971.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [ucie/1064](IP-ucie-1064.md) | 기동 순서와 조기 요청 | full | [blocked](V-ucie-1064.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/phy](IP-hbf-phy.md) | 64레인 UCIe PHY | deferred | [deferred](V-hbf-phy.md) | [phy · 별도 판정](PNR-phy.md) |
| [ucie/995](IP-ucie-995.md) | Streaming·Format 6 협상 | full | [pass](V-ucie-995.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999](IP-ucie-999.md) | 재훈련 중 세션 유지 | full | [pass](V-ucie-999.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999_2](IP-ucie-999_2.md) | 플릿 재전송과 순서 보존 | full | [pass · 관찰](V-ucie-999_2.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999_3](IP-ucie-999_3.md) | 저전력 L1·L2 | absent | [gap](V-ucie-999_3.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1004](IP-ucie-1004.md) | 독립 협상과 무응답 처리 | full | [pass](V-ucie-1004.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1012](IP-ucie-1012.md) | Link Capability 조회 | unknown | [gap](V-ucie-1012.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1014](IP-ucie-1014.md) | 플릿 헤더와 CRC | full | [pass · 관찰](V-ucie-1014.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |

## [AXI over UCIe](SS-AOU.md) · [SOC-02](SOC-02.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/types](IP-hbf-types.md) | AxUSER의 명령 종류 구분 | full | [gap](V-hbf-types.md) | [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [ucie/1314](IP-ucie-1314.md) | AXI 응답 귀속 | full | [pass](V-ucie-1314.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3357](IP-ucie-3357.md) | 채널별 흐름 제어 | full | [pass](V-ucie-3357.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3360](IP-ucie-3360.md) | 호스트 데이터 폭 변환 | absent | [gap](V-ucie-3360.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3366.1](IP-ucie-3366.1.md) | Sync 메시지 | absent | [gap](V-ucie-3366.1.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.2](IP-ucie-3366.2.md) | 8비트 SYNC | absent | [gap](V-ucie-3366.2.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.3](IP-ucie-3366.3.md) | 9비트 USER | partial | [gap](V-ucie-3366.3.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.4](IP-ucie-3366.4.md) | 14비트 ID | partial | [gap](V-ucie-3366.4.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.5](IP-ucie-3366.5.md) | Error 메시지 | absent | [gap](V-ucie-3366.5.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |

## [NAND 명령 스케줄러](SS-CMD.md) · [SOC-03](SOC-03.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | NAND 명령과 스케줄링 | full | [gap](V-hbf-nand_cmd.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N01](IP-nand-N01.md) | 두 코어 채널의 명령 분배 | full | [pass](V-nand-N01.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N02](IP-nand-N02.md) | 명령 정체 중 페이로드 유지 | full | [pass](V-nand-N02.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N03](IP-nand-N03.md) | 무정체 명령 발행 간격 | full | [pass](V-nand-N03.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N04](IP-nand-N04.md) | 쓰기·소거 기아 방지 | full | [pass](V-nand-N04.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N05](IP-nand-N05.md) | 플레인 busy 반영 공백 차단 | full | [pass](V-nand-N05.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N06](IP-nand-N06.md) | 센스 보고 역압과 중복 방지 | full | [pass](V-nand-N06.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N07](IP-nand-N07.md) | 부팅 엔진과 일반 경로 소유권 전환 | full | [pass](V-nand-N07.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N08](IP-nand-N08.md) | 코어 리셋 후 명령 진행 복구 | full | [pass](V-nand-N08.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |
| [nand/N09](IP-nand-N09.md) | 무응답 플레인 격리와 복귀 | partial | [gap](V-nand-N09.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |

## [부팅과 복구](SS-BOOT.md) · [SOC-03](SOC-03.md)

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

## [NAND 코어 모델과 장치](SS-MEDIA.md) · [SOC-03](SOC-03.md)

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

## [오류 정정과 읽기 재시도](SS-ECC.md) · [SOC-03](SOC-03.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/ecc](IP-hbf-ecc.md) | 오류 정정과 비트 손실률 | full | [blocked](V-hbf-ecc.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N28](IP-nand-N28.md) | 코드워드의 오류 정정 경계 | full | [pass](V-nand-N28.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N31](IP-nand-N31.md) | 고정정 워드 경고와 데이터 유효성 | full | [pass](V-nand-N31.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [need/retry](IP-hbf-retry.md) | 읽기 전압을 바꿔 재시도 | partial | [gap](V-hbf-retry.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N29](IP-nand-N29.md) | 호스트·자동 판독 재시도 | full | [pass](V-nand-N29.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N32](IP-nand-N32.md) | 수명·온도별 원시 셀 오류 분포 | unknown | [gap](V-nand-N32.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N33](IP-nand-N33.md) | 정정 후 비트 오류율 한계 | unknown | [gap](V-nand-N33.md) | [media · 별도 판정](PNR-media.md) |

## [블록 관리와 수명](SS-FTL.md) · [SOC-03](SOC-03.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_count](IP-hbf-read_count.md) | 블록별 읽기 횟수와 경고 | full | [pass](V-hbf-read_count.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | 불량 블록 교체와 퇴역 | full | [gap](V-hbf-bad_blocks.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/reduced](IP-hbf-reduced.md) | 퇴역 블록 지도 유지 | full | [gap](V-hbf-reduced.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/wear](IP-hbf-wear.md) | 마모 평준화 | full | [gap](V-hbf-wear.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/zones](IP-hbf-zones.md) | 영역 교환과 소거 횟수 | full | [pass](V-hbf-zones.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N35](IP-nand-N35.md) | 불량 블록 교체와 예비 소진 | full | [pass](V-nand-N35.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N36](IP-nand-N36.md) | 마지막 예비 블록 경보 | partial | [gap](V-nand-N36.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N37](IP-nand-N37.md) | 마모 분산 모드 전환 | full | [pass](V-nand-N37.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N38](IP-nand-N38.md) | 한계 및 평균 P/E 횟수 조회 | full | [pass](V-nand-N38.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N39](IP-nand-N39.md) | 리프레시용 물리 블록 읽기 횟수 | full | [pass](V-nand-N39.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/refresh](IP-hbf-refresh.md) | 보존을 위한 데이터 재기록 | full | [gap](V-hbf-refresh.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N34](IP-nand-N34.md) | 프로그램 실패의 오류 범위 | full | [pass](V-nand-N34.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N40](IP-nand-N40.md) | 고온 대기 중 데이터 보존 | unknown | [gap](V-nand-N40.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N41](IP-nand-N41.md) | 전원 차단 후 보존 한계 고지 | partial | [gap](V-nand-N41.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N43](IP-nand-N43.md) | 읽기 교란 한계와 리프레시 여유 | partial | [gap](V-nand-N43.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N44](IP-nand-N44.md) | 인접 셀 프로그램 교란과 부분 손상 | unknown | [gap](V-nand-N44.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N42](IP-nand-N42.md) | 수명 종료와 호스트 경보 정책 | partial | [gap](V-nand-N42.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [system · 별도 판정](PNR-system.md) |

## [전문가·어텐션 실행](SS-EXEC.md) · [SOC-04](SOC-04.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R1](IP-npu-R1.md) | 전문가 가중치 공급 대역폭 | full | [gap](V-npu-R1.md) | [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R4](IP-npu-R4.md) | 전문가 형상·선택 수·활성값 폭 | partial | [gap](V-npu-R4.md) | [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R5](IP-npu-R5.md) | 어텐션의 키·값·헤드·블록 형상 | partial | [gap](V-npu-R5.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [attn_head · accepted](PNR-attn_head.md) |
| [npu/R6](IP-npu-R6.md) | 인덱스 검색과 상위 블록 선택 | partial | [gap](V-npu-R6.md) | [block_topk · accepted](PNR-block_topk.md) |
| [npu/R7](IP-npu-R7.md) | 길이가 다른 요청의 동시 실행 | partial | [gap](V-npu-R7.md) | [model · 별도 판정](PNR-model.md) |
| [npu/R8](IP-npu-R8.md) | 모델과 문맥 길이별 플래시 활용률 | model | [pass (모델)](V-npu-R8.md) | [model · 별도 판정](PNR-model.md) |

## [메모리·인터커넥트](SS-NOC.md) · [SOC-04](SOC-04.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R2](IP-npu-R2.md) | HBM에 둔 가중치 링 | full | [gap](V-npu-R2.md) | [hbm_ctrl_ram · clock tree](PNR-hbm_ctrl_ram.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R9](IP-npu-R9.md) | 메모리 평면의 동시 처리량 | full | [gap](V-npu-R9.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R10](IP-npu-R10.md) | 블록 반환 지연의 99백분위수 | full | [gap](V-npu-R10.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R11](IP-npu-R11.md) | 포트의 읽기·쓰기 동시 처리량 | full | [gap](V-npu-R11.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R12](IP-npu-R12.md) | 다이 간 양방향 브리지 | full | [gap](V-npu-R12.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R13](IP-npu-R13.md) | 두 번째 평면의 활성값과 합계 전송 | full | [gap](V-npu-R13.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R17](IP-npu-R17.md) | 타일 간 클록 위상 여유 | full | [gap](V-npu-R17.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R18](IP-npu-R18.md) | 합성 후 블록·컨트롤러 주파수 | partial | [gap](V-npu-R18.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R20](IP-npu-R20.md) | 다이 면적과 배선 사용률 | partial | [gap](V-npu-R20.md) | [package · 별도 판정](PNR-package.md) |

## [실행 제어·펌웨어](SS-FW.md) · [SOC-04](SOC-04.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R3](IP-npu-R3.md) | 한 회로와 펌웨어로 여러 모델 실행 | partial | [blocked](V-npu-R3.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R14](IP-npu-R14.md) | 전문가 엔진의 제어 대기 방지 | full | [gap](V-npu-R14.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R16](IP-npu-R16.md) | 제어 CPU의 발행 시간과 점유율 | full | [gap](V-npu-R16.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R21](IP-npu-R21.md) | 백그라운드 플래시 관리 | full | [gap](V-npu-R21.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R22](IP-npu-R22.md) | 호스트 명령 크기와 로짓 보존 | partial | [gap](V-npu-R22.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R15](IP-npu-R15.md) | 어텐션 타일의 제어 대기 방지 | partial | [gap](V-npu-R15.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R19](IP-npu-R19.md) | 플래시 페이지 유실 기록과 스텝 재실행 | partial | [gap](V-npu-R19.md) | [npu_rd_lane · clock tree](PNR-npu_rd_lane.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R23](IP-npu-R23.md) | 쓰기 완료 뒤 읽기와 반복 결정성 | partial | [gap](V-npu-R23.md) | [system · 별도 판정](PNR-system.md) / [software · 별도 판정](PNR-software.md) |

## [수직 연결과 진단](SS-TSV.md) · [SOC-05](SOC-05.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [tsv/T01](IP-tsv-T01.md) | 양방향 데이터와 비트 순서 | full | [pass](V-tsv-T01.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T02](IP-tsv-T02.md) | 정체 중 명령 무손실 전달 | full | [pass](V-tsv-T02.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T03](IP-tsv-T03.md) | 경로별 리셋과 플레인 상태 분리 | full | [pass](V-tsv-T03.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T04](IP-tsv-T04.md) | 베이스·코어 사이 불량 TSV 위치 검출 | absent | [gap](V-tsv-T04.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T05](IP-tsv-T05.md) | 단선과 고정값 고장 검출 | absent | [gap](V-tsv-T05.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T06](IP-tsv-T06.md) | 인접 TSV 브리지 검출 | absent | [gap](V-tsv-T06.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T07](IP-tsv-T07.md) | 간헐 불량선 검출 민감도 | absent | [gap](V-tsv-T07.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T08](IP-tsv-T08.md) | 진단 제어선 이중화 | absent | [gap](V-tsv-T08.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T09](IP-tsv-T09.md) | 코어 다이 루프백 | absent | [gap](V-tsv-T09.md) | [missing · 별도 판정](PNR-missing.md) |

## [TSV 수리](SS-REPAIR.md) · [SOC-05](SOC-05.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/tsv](IP-hbf-tsv.md) | 불량 수직 연결 검출과 예비선 전환 | deferred | [deferred](V-hbf-tsv.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T10](IP-tsv-T10.md) | 불량선과 예비선의 대응표 | absent | [gap](V-tsv-T10.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T11](IP-tsv-T11.md) | 32개 신호당 예비선 한 개 배정 | absent | [gap](V-tsv-T11.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T12](IP-tsv-T12.md) | 시프트 복구의 양단 일치 | absent | [gap](V-tsv-T12.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T13](IP-tsv-T13.md) | 그룹 내 복수 불량 시 안전 정지 | absent | [gap](V-tsv-T13.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T14](IP-tsv-T14.md) | 그룹 간 복구 독립성 | absent | [gap](V-tsv-T14.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T15](IP-tsv-T15.md) | 전원 인가 시 복구 표 선적용 | absent | [gap](V-tsv-T15.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T16](IP-tsv-T16.md) | 복구 표 자체의 부팅 의존성 | unknown | [gap](V-tsv-T16.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T17](IP-tsv-T17.md) | 복구 표 갱신의 원자성 | unknown | [gap](V-tsv-T17.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T18](IP-tsv-T18.md) | 수리 후 처리량과 배선 지연 | absent | [gap](V-tsv-T18.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T19](IP-tsv-T19.md) | HS_REP_CAP 능력 조회 | absent | [gap](V-tsv-T19.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T20](IP-tsv-T20.md) | SELF_REP 수리 실행 | absent | [gap](V-tsv-T20.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T21](IP-tsv-T21.md) | SELF_REP_RESULTS 판독 | absent | [gap](V-tsv-T21.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T22](IP-tsv-T22.md) | 기동·ADMIN·자가수리의 공통 진단 | absent | [gap](V-tsv-T22.md) | [missing · 별도 판정](PNR-missing.md) |

## [다이와 패키지](SS-PKG.md) · [SOC-05](SOC-05.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/outline](IP-hbf-outline.md) | 베이스 다이 크기와 모듈 배치 | partial | [gap](V-hbf-outline.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T23](IP-tsv-T23.md) | 적층 순서와 미러링 연결성 | unknown | [gap](V-tsv-T23.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T24](IP-tsv-T24.md) | TSV 지연·누화·스큐 예산 | unknown | [gap](V-tsv-T24.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T25](IP-tsv-T25.md) | 전원 TSV 전류와 접지 귀환 | unknown | [gap](V-tsv-T25.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T26](IP-tsv-T26.md) | 응력 금지영역과 본딩 정렬 | unknown | [gap](V-tsv-T26.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T27](IP-tsv-T27.md) | 열 사이클 후 접속 신뢰성 | unknown | [gap](V-tsv-T27.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T28](IP-tsv-T28.md) | 적층 수율과 예비선 정책 | unknown | [gap](V-tsv-T28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S25](IP-sys-S25.md) | 외부·다이 간 범프 ESD 등급 구분 | unknown | [gap](V-sys-S25.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S26](IP-sys-S26.md) | 전원 범프의 외부 보호 | unknown | [gap](V-sys-S26.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S27](IP-sys-S27.md) | MTBF와 연간 고장률 근거 | unknown | [gap](V-sys-S27.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S28](IP-sys-S28.md) | 다이별 선별과 적층 단계별 추적 | unknown | [gap](V-sys-S28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S29](IP-sys-S29.md) | 전원·열·타이밍 동시 최악 조건 | unknown | [gap](V-sys-S29.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S30](IP-sys-S30.md) | 조립·보드 연결 최종 일치 | unknown | [gap](V-sys-S30.md) | [package · 별도 판정](PNR-package.md) |

## [관리와 레지스터](SS-MGMT.md) · [SOC-06](SOC-06.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/admin_feature](IP-hbf-admin_feature.md) | 기능 설정과 조회 | full | [pass](V-hbf-admin_feature.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_erase](IP-hbf-admin_erase.md) | 보안 소거 | full | [pass](V-hbf-admin_erase.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_log](IP-hbf-admin_log.md) | 상태와 오류 로그 | full | [gap](V-hbf-admin_log.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_reg](IP-hbf-admin_reg.md) | 메인밴드 레지스터 접근 | full | [gap](V-hbf-admin_reg.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/mmio](IP-hbf-mmio.md) | 채널 제어와 상태 레지스터 | full | [pass](V-hbf-mmio.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/irq](IP-hbf-irq.md) | 호스트 인터럽트 | full | [gap](V-hbf-irq.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_ucie](IP-hbf-admin_ucie.md) | UCIe 오류 카운터 | partial | [gap](V-hbf-admin_ucie.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [need/sideband](IP-hbf-sideband.md) | UCIe 사이드밴드 레지스터 접근 | partial | [gap](V-hbf-sideband.md) | [hbf_sbreg · accepted](PNR-hbf_sbreg.md) / [hbf_sbreg_host · accepted](PNR-hbf_sbreg_host.md) |

## [전원·리셋](SS-POWER.md) · [SOC-06](SOC-06.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/always_on](IP-hbf-always_on.md) | 상시 전원 레지스터 | full | [gap](V-hbf-always_on.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/resets](IP-hbf-resets.md) | 외부 리셋과 데이터 보존 | full | [gap](V-hbf-resets.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/soft_reset](IP-hbf-soft_reset.md) | 레지스터를 통한 리셋 | full | [blocked](V-hbf-soft_reset.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/power_up](IP-hbf-power_up.md) | 전원 인가와 READY 진입 | full | [blocked](V-hbf-power_up.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [sys/S01](IP-sys-S01.md) | 전원 인가 순서와 램프 시작 | partial | [gap](V-sys-S01.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S02](IP-sys-S02.md) | 전원 상승·하강 기울기 | unknown | [gap](V-sys-S02.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S03](IP-sys-S03.md) | 전원 레일 관계와 종료 순서 | unknown | [gap](V-sys-S03.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S04](IP-sys-S04.md) | 고전압 감시 핀과 절연 | unknown | [gap](V-sys-S04.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S05](IP-sys-S05.md) | 외부 기준 클록과 내부 변환 | partial | [gap](V-sys-S05.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S06](IP-sys-S06.md) | 순간 저전압과 역급전 차단 | partial | [gap](V-sys-S06.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S07](IP-sys-S07.md) | 기동 스트랩과 장치 식별 | partial | [gap](V-sys-S07.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [package · 별도 판정](PNR-package.md) |

## [온도 제어](SS-THERM.md) · [SOC-06](SOC-06.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/heat](IP-hbf-heat.md) | 온도 단계별 제어 | full | [gap](V-hbf-heat.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/cattrip](IP-hbf-cattrip.md) | 과열 경보와 상태 유지 | partial | [gap](V-hbf-cattrip.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S08](IP-sys-S08.md) | 동작 접합온도와 센서 판독 | partial | [gap](V-sys-S08.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S09](IP-sys-S09.md) | 온도 경계의 스로틀 상태 전이 | full | [pass](V-sys-S09.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S10](IP-sys-S10.md) | 과열 경보 유지와 해제 | full | [pass](V-sys-S10.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S11](IP-sys-S11.md) | 제한 비율 계산과 제어 주기 | full | [pass](V-sys-S11.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S12](IP-sys-S12.md) | 채널 리셋 후 제한 비율 재균형 | full | [pass](V-sys-S12.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S13](IP-sys-S13.md) | 냉각 상실 시 패키지 안전 종료 | partial | [gap](V-sys-S13.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |
| [sys/S14](IP-sys-S14.md) | 센서 고장과 갱신 지연 대응 | partial | [gap](V-sys-S14.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |

## [자가시험과 접근 제어](SS-TEST.md) · [SOC-06](SOC-06.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/admin_bist](IP-hbf-admin_bist.md) | 내장 자가 시험 | deferred | [deferred](V-hbf-admin_bist.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/test_ports](IP-hbf-test_ports.md) | IEEE 1500과 직접 접근 시험 포트 | deferred | [deferred](V-hbf-test_ports.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/firmware](IP-hbf-firmware.md) | 펌웨어 다운로드 | deferred | [deferred](V-hbf-firmware.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/security](IP-hbf-security.md) | 암호화와 기동 시 소거 | deferred | [deferred](V-hbf-security.md) | [optional · 별도 판정](PNR-optional.md) |
| [sys/S15](IP-sys-S15.md) | IEEE 1500 명령 선택과 채널 격리 | absent | [gap](V-sys-S15.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S16](IP-sys-S16.md) | DA 접근 잠금 유지 | full | [pass](V-sys-S16.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S17](IP-sys-S17.md) | DA 비활성 조건에서 우회 접근 차단 | partial | [gap](V-sys-S17.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S18](IP-sys-S18.md) | 파괴성 자가시험의 실행 승인과 배타성 | absent | [gap](V-sys-S18.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S19](IP-sys-S19.md) | 범위 지정 기록·판독 자가시험 | absent | [gap](V-sys-S19.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S20](IP-sys-S20.md) | 비파괴 읽기 상태 검사 | absent | [gap](V-sys-S20.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S21](IP-sys-S21.md) | 자가시험 무응답 복구 | absent | [gap](V-sys-S21.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S22](IP-sys-S22.md) | 검증되지 않은 펌웨어의 활성화 방지 | absent | [gap](V-sys-S22.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S23](IP-sys-S23.md) | 출하 후 디버그 권한 전환 | unknown | [gap](V-sys-S23.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S24](IP-sys-S24.md) | 전원 차단 후 모델 데이터 보호 | unknown | [gap](V-sys-S24.md) | [missing · 별도 판정](PNR-missing.md) |

## [출하 조건과 장애 격리](SS-QUAL.md) · [SOC-06](SOC-06.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [sys/S31](IP-sys-S31.md) | 미완료 DMA와 링크 단절의 원자성 | partial | [gap](V-sys-S31.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S32](IP-sys-S32.md) | 늦은 응답과 재사용 ID 분리 | partial | [gap](V-sys-S32.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S33](IP-sys-S33.md) | 스텝 경계의 그룹 번호 재사용 | partial | [gap](V-sys-S33.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S34](IP-sys-S34.md) | 한 스택의 장애 격리와 부분 운전 | partial | [gap](V-sys-S34.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S35](IP-sys-S35.md) | 64개 채널 전체의 데이터 오류 전파 | partial | [gap](V-sys-S35.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S36](IP-sys-S36.md) | 혼합 부하 QoS와 장시간 진행 | partial | [gap](V-sys-S36.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S37](IP-sys-S37.md) | 클록·리셋 도메인 경계 전수 점검 | partial | [gap](V-sys-S37.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S38](IP-sys-S38.md) | 생산 리비전 혼합과 인터페이스 식별 | unknown | [gap](V-sys-S38.md) | [system · 별도 판정](PNR-system.md) |

## [NAND 후보와 근거](SS-PROFILE.md) · [SOC-07](SOC-07.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | 4 Gb SLC 기능 기준 | unassessed | [시험 예정](V-NAND-REF-01.md) | [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md) |
| [NAND-REF-02](IP-NAND-REF-02.md) | SK hynix 321단 1 Tb TLC | unassessed | [차단](V-NAND-REF-02.md) | [media · external](PNR-media.md) |
| [NAND-REF-03](IP-NAND-REF-03.md) | V10 375단 전력 효율 비교 | unassessed | [차단](V-NAND-REF-03.md) | [media · external](PNR-media.md) / [package · external](PNR-package.md) |
| [NAND-REF-04](IP-NAND-REF-04.md) | XL-FLASH Gen3 저지연 비교 | unassessed | [시험 예정](V-NAND-REF-04.md) | [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md) |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF 내부 코어 계약 | unassessed | [차단](V-NAND-REF-05.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md) |

## [ONFI 장치 탐색과 전송](SS-ONFI.md) · [SOC-07](SOC-07.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-ONFI-01](IP-NAND-ONFI-01.md) | 부팅 시 장치 식별 | unassessed | [시험 예정](V-NAND-ONFI-01.md) | [hbf_boot · not_run](PNR-hbf_boot.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-02](IP-NAND-ONFI-02.md) | ONFI 6.0 고속 모드 | unassessed | [조건부](V-NAND-ONFI-02.md) | [phy · external](PNR-phy.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-03](IP-NAND-ONFI-03.md) | 경로와 처리량 단위 분리 | unassessed | [시험 예정](V-NAND-ONFI-03.md) | [model · not_applicable](PNR-model.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | 타이밍·순서·장애 복구 | unassessed | [시험 예정](V-NAND-ONFI-04.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) / [media · external](PNR-media.md) |

## [NAND 병렬성과 유효 공급량](SS-SUPPLY.md) · [SOC-08](SOC-08.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-BW-01](IP-NAND-BW-01.md) | 플레인 공급량 하한 | unassessed | [시험 예정](V-NAND-BW-01.md) | [model · not_applicable](PNR-model.md) / [hbf_rd_core · not_run](PNR-hbf_rd_core.md) |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) |
| [NAND-BW-03](IP-NAND-BW-03.md) | 전 채널 SG3 유효 대역폭 | unassessed | [차단](V-NAND-BW-03.md) | [hbf_base_die_ch · not_run](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md) |
| [NAND-BW-04](IP-NAND-BW-04.md) | 속도 등급과 스택 구성 | unassessed | [시험 예정](V-NAND-BW-04.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |

## [저장 형식과 판독 복구](SS-MARGIN.md) · [SOC-08](SOC-08.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | BCH 저장 공간 경계 | unassessed | [시험 예정](V-NAND-ECC-01.md) | [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md) |
| [NAND-ECC-02](IP-NAND-ECC-02.md) | BCH와 LDPC 선택 평가 | unassessed | [조건부](V-NAND-ECC-02.md) | [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | 적응형 읽기와 매핑 세대 | unassessed | [차단](V-NAND-ECC-03.md) | [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) / [hbf_wr_dir · not_run](PNR-hbf_wr_dir.md) / [hbf_dat · not_run](PNR-hbf_dat.md) |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | 오류 경계와 FW 반환 | unassessed | [시험 예정](V-NAND-ECC-04.md) | [hbf_rd_port · not_run](PNR-hbf_rd_port.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md) |

## [열·내구성·FTL 운영](SS-LIFE.md) · [SOC-08](SOC-08.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | 수명과 교란에 따른 판독 한계 | unassessed | [차단](V-NAND-LIFE-01.md) | [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [media · external](PNR-media.md) |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | FTL 원자성·퇴역·예비 소진 | unassessed | [시험 예정](V-NAND-LIFE-02.md) | [hbf_boot · not_run](PNR-hbf_boot.md) / [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) |
| [NAND-LIFE-03](IP-NAND-LIFE-03.md) | 열 평형과 지속 대역폭 | unassessed | [차단](V-NAND-LIFE-03.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [package · external](PNR-package.md) |
| [NAND-LIFE-04](IP-NAND-LIFE-04.md) | FW 기동과 유지보수 상태 | unassessed | [시험 예정](V-NAND-LIFE-04.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md) |

## [프로토콜 선택과 AXI 전송](SS-STREAM.md) · [SOC-09](SOC-09.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-TOP](IP-UCIE-TOP.md) | 단일 모듈과 채널 독립성 | unassessed | [시험 예정](V-UCIE-TOP.md) | [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md) |
| [UCIE-NEG](IP-UCIE-NEG.md) | Streaming과 Format 6의 양단 협상 | unassessed | [시험 예정](V-UCIE-NEG.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-GATE](IP-UCIE-GATE.md) | 링크 기동과 첫 거래 경계 | unassessed | [차단](V-UCIE-GATE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-FORMAT](IP-UCIE-FORMAT.md) | Format 6 바이트 소유권 | unassessed | [시험 예정](V-UCIE-FORMAT.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AOU](IP-UCIE-AOU.md) | AoU HBF Profile 선택과 Sync | unassessed | [차단](V-UCIE-AOU.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AXI](IP-UCIE-AXI.md) | 다중 포트 AXI 식별과 크레딧 | unassessed | [차단](V-UCIE-AXI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AOUERR](IP-UCIE-AOUERR.md) | AoU 오류 메시지 책임 | unassessed | [차단](V-UCIE-AOUERR.md) | [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) / [missing · unallocated](PNR-missing.md) |

## [어댑터와 재전송](SS-REPLAY.md) · [SOC-09](SOC-09.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-HDR](IP-UCIE-HDR.md) | 재시도 헤더와 NOP | unassessed | [시험 예정](V-UCIE-HDR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-CRC](IP-UCIE-CRC.md) | 두 구간 CRC와 비트 순서 | unassessed | [시험 예정](V-UCIE-CRC.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-REPLAY](IP-UCIE-REPLAY.md) | ACK·NAK와 순번 순환 | unassessed | [시험 예정](V-UCIE-REPLAY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | 무표시 유실·중복의 처리 계약 | unassessed | [차단](V-UCIE-LOSS.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-VENDOR](IP-UCIE-VENDOR.md) | 전용 순번 확장의 격리 | unassessed | [조건부](V-UCIE-VENDOR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-STATE](IP-UCIE-STATE.md) | 재훈련과 세션 보존 | unassessed | [시험 예정](V-UCIE-STATE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-PM](IP-UCIE-PM.md) | L1·L2 진입과 거절 | unassessed | [조건부](V-UCIE-PM.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-PARITY](IP-UCIE-PARITY.md) | 실시간 패리티 시험 | unassessed | [조건부](V-UCIE-PARITY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |

## [FDI와 RDI 경계](SS-IFACE.md) · [SOC-09](SOC-09.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-RDI](IP-UCIE-RDI.md) | RDI 리셋·클록·데이터 전송 | unassessed | [시험 예정](V-UCIE-RDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-FDI](IP-UCIE-FDI.md) | FDI 기동과 수신 활성화 | unassessed | [시험 예정](V-UCIE-FDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | 저지연 플릿의 수신 취소 | unassessed | [시험 예정](V-UCIE-CANCEL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-STALL](IP-UCIE-STALL.md) | Stall 요청·승인과 경계 | unassessed | [시험 예정](V-UCIE-STALL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |

## [사이드밴드 패킷과 진행 보장](SS-SB.md) · [SOC-09](SOC-09.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-SBREG](IP-UCIE-SBREG.md) | 사이드밴드 레지스터 요청 | unassessed | [시험 예정](V-UCIE-SBREG.md) | [hbf_sbreg · not_run](PNR-hbf_sbreg.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | 데이터 유무별 사이드밴드 메시지 | unassessed | [시험 예정](V-UCIE-SBMSG.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg · not_run](PNR-hbf_sbreg.md) |
| [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) | 사이드밴드 진행·무결성 | unassessed | [시험 예정](V-UCIE-SBCREDIT.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) |

## [논리 PHY와 훈련](SS-TRAIN.md) · [SOC-10](SOC-10.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-LANE](IP-UCIE-LANE.md) | 바이트·레인·Valid 정렬 | unassessed | [시험 예정](V-UCIE-LANE.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SBINIT](IP-UCIE-SBINIT.md) | 측대역 초기화와 기동 실패 | unassessed | [시험 예정](V-UCIE-SBINIT.md) | [phy · external](PNR-phy.md) |
| [UCIE-REPAIR](IP-UCIE-REPAIR.md) | 메인밴드 초기화와 레인 수리 | unassessed | [시험 예정](V-UCIE-REPAIR.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-TRAIN](IP-UCIE-TRAIN.md) | 훈련 시퀀스와 속도 확정 | unassessed | [시험 예정](V-UCIE-TRAIN.md) | [phy · external](PNR-phy.md) |
| [UCIE-RECAL](IP-UCIE-RECAL.md) | 운영 중 재보정과 오류 경로 | unassessed | [조건부](V-UCIE-RECAL.md) | [phy · external](PNR-phy.md) |

## [전기 계층과 패키지](SS-SI.md) · [SOC-10](SOC-10.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-BUMP](IP-UCIE-BUMP.md) | UCIe-A x64 패키지 연결 | unassessed | [차단](V-UCIE-BUMP.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-TXRX](IP-UCIE-TXRX.md) | 전기 송수신과 등화 | unassessed | [차단](V-UCIE-TXRX.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-CLOCK](IP-UCIE-CLOCK.md) | 클록·전원·유휴 상태 | unassessed | [차단](V-UCIE-CLOCK.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SBPHY](IP-UCIE-SBPHY.md) | 사이드밴드 전기 경계 | unassessed | [차단](V-UCIE-SBPHY.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-BER](IP-UCIE-BER.md) | BER 경계와 재전송 능력 | unassessed | [차단](V-UCIE-BER.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |

## [링크 FW와 관리 기능](SS-LINKFW.md) · [SOC-10](SOC-10.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-DISC](IP-UCIE-DISC.md) | Streaming 소프트웨어 발견 경로 | unassessed | [차단](V-UCIE-DISC.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-CSR](IP-UCIE-CSR.md) | 링크 제어와 원인 캡처 | unassessed | [시험 예정](V-UCIE-CSR.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-LOG](IP-UCIE-LOG.md) | 오류 분류·원인 보존과 IRQ | unassessed | [시험 예정](V-UCIE-LOG.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-MGMT](IP-UCIE-MGMT.md) | 관리 프로토콜과 UDA 선택 | unassessed | [조건부](V-UCIE-MGMT.md) | [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-POWER](IP-UCIE-POWER.md) | 고속 제한과 비상 종료 선택 | unassessed | [조건부](V-UCIE-POWER.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [optional · unallocated](PNR-optional.md) |
| [UCIE-ENUM](IP-UCIE-ENUM.md) | 선택 열거·인터럽트와 UEDT | unassessed | [조건부](V-UCIE-ENUM.md) | [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md) |

## [적합성·독립 상대·제외 범위](SS-COMPLY.md) · [SOC-10](SOC-10.md)

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-GOLD](IP-UCIE-GOLD.md) | 독립 상대와 어댑터 준수 시험 | unassessed | [차단](V-UCIE-GOLD.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [system · external](PNR-system.md) |
| [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) | 독립 PHY 적합성 시험 | unassessed | [차단](V-UCIE-PHYTEST.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SCOPE](IP-UCIE-SCOPE.md) | 비채택 구성의 광고 차단 | unassessed | [시험 예정](V-UCIE-SCOPE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [optional · unallocated](PNR-optional.md) |

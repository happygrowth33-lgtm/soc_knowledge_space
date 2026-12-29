# Channel management

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-ER-SEC · Management erase sequencer](../microarchitecture/MA-ER-SEC.md) · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md) · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`PNR-hbf_mgt` · [Guide](../guide.md) · [Design status](../../index.html)

Handle registers, management commands, logs and temperature limits.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_mgt)

## 설계 기록 · hbf_mgt

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

registers, ADMIN commands, log, heat control

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_mgt_asap7_900_cg_hard_e1 | 31,568 | 1 | 1,204 / 795 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/grades](IP-hbf-grades.md) | 속도 등급과 채널별 AXI 포트 | partial | [gap](V-hbf-grades.md) |
| [need/geometry](IP-hbf-geometry.md) | 다이·플레인·페이지 구성 정보 | full | [gap](V-hbf-geometry.md) |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) |
| [need/read_count](IP-hbf-read_count.md) | 블록별 읽기 횟수와 경고 | full | [pass](V-hbf-read_count.md) |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | 불량 블록 교체와 퇴역 | full | [gap](V-hbf-bad_blocks.md) |
| [need/reduced](IP-hbf-reduced.md) | 퇴역 블록 지도 유지 | full | [gap](V-hbf-reduced.md) |
| [need/wear](IP-hbf-wear.md) | 마모 평준화 | full | [gap](V-hbf-wear.md) |
| [need/zones](IP-hbf-zones.md) | 영역 교환과 소거 횟수 | full | [pass](V-hbf-zones.md) |
| [nand/N35](IP-nand-N35.md) | 불량 블록 교체와 예비 소진 | full | [pass](V-nand-N35.md) |
| [nand/N36](IP-nand-N36.md) | 마지막 예비 블록 경보 | partial | [gap](V-nand-N36.md) |
| [nand/N37](IP-nand-N37.md) | 마모 분산 모드 전환 | full | [pass](V-nand-N37.md) |
| [nand/N38](IP-nand-N38.md) | 한계 및 평균 P/E 횟수 조회 | full | [pass](V-nand-N38.md) |
| [nand/N39](IP-nand-N39.md) | 리프레시용 물리 블록 읽기 횟수 | full | [pass](V-nand-N39.md) |
| [nand/N42](IP-nand-N42.md) | 수명 종료와 호스트 경보 정책 | partial | [gap](V-nand-N42.md) |
| [need/admin_feature](IP-hbf-admin_feature.md) | 기능 설정과 조회 | full | [pass](V-hbf-admin_feature.md) |
| [need/admin_erase](IP-hbf-admin_erase.md) | 보안 소거 | full | [pass](V-hbf-admin_erase.md) |
| [need/admin_log](IP-hbf-admin_log.md) | 상태와 오류 로그 | full | [gap](V-hbf-admin_log.md) |
| [need/admin_reg](IP-hbf-admin_reg.md) | 메인밴드 레지스터 접근 | full | [gap](V-hbf-admin_reg.md) |
| [need/mmio](IP-hbf-mmio.md) | 채널 제어와 상태 레지스터 | full | [pass](V-hbf-mmio.md) |
| [need/irq](IP-hbf-irq.md) | 호스트 인터럽트 | full | [gap](V-hbf-irq.md) |
| [need/admin_ucie](IP-hbf-admin_ucie.md) | UCIe 오류 카운터 | partial | [gap](V-hbf-admin_ucie.md) |
| [need/heat](IP-hbf-heat.md) | 온도 단계별 제어 | full | [gap](V-hbf-heat.md) |
| [need/cattrip](IP-hbf-cattrip.md) | 과열 경보와 상태 유지 | partial | [gap](V-hbf-cattrip.md) |
| [sys/S08](IP-sys-S08.md) | 동작 접합온도와 센서 판독 | partial | [gap](V-sys-S08.md) |
| [sys/S09](IP-sys-S09.md) | 온도 경계의 스로틀 상태 전이 | full | [pass](V-sys-S09.md) |
| [sys/S10](IP-sys-S10.md) | 과열 경보 유지와 해제 | full | [pass](V-sys-S10.md) |
| [sys/S11](IP-sys-S11.md) | 제한 비율 계산과 제어 주기 | full | [pass](V-sys-S11.md) |
| [sys/S12](IP-sys-S12.md) | 채널 리셋 후 제한 비율 재균형 | full | [pass](V-sys-S12.md) |
| [sys/S13](IP-sys-S13.md) | 냉각 상실 시 패키지 안전 종료 | partial | [gap](V-sys-S13.md) |
| [sys/S14](IP-sys-S14.md) | 센서 고장과 갱신 지연 대응 | partial | [gap](V-sys-S14.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-04](IP-NAND-BW-04.md) | 속도 등급과 스택 구성 | unassessed | [시험 예정](V-NAND-BW-04.md) |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | 오류 경계와 FW 반환 | unassessed | [시험 예정](V-NAND-ECC-04.md) |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | 수명과 교란에 따른 판독 한계 | unassessed | [차단](V-NAND-LIFE-01.md) |
| [NAND-LIFE-03](IP-NAND-LIFE-03.md) | 열 평형과 지속 대역폭 | unassessed | [차단](V-NAND-LIFE-03.md) |
| [NAND-LIFE-04](IP-NAND-LIFE-04.md) | FW 기동과 유지보수 상태 | unassessed | [시험 예정](V-NAND-LIFE-04.md) |
| [UCIE-POWER](IP-UCIE-POWER.md) | 고속 제한과 비상 종료 선택 | unassessed | [조건부](V-UCIE-POWER.md) |

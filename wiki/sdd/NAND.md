# NAND · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-NAND-BW-01

**[NAND-BW-01](../../index.html#sdd/NAND-BW-01) · How many planes can feed one channel?**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-01](../trace/IP-NAND-BW-01.md) → [V-NAND-BW-01](../trace/V-NAND-BW-01.md)

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY](../microarchitecture/MA-PROPOSED-SUPPLY.md#ip-nand-bw-01) (proposed)

**요구사항** 4,096 B 단위에서 채널당 192 GB/s에 필요한 독립 플레인 수를 올림 계산한다. 128개면 이상적 tR 상한은 약 2.731 µs다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_rd_core.sv`. 2 µs와 3 µs의 최소 수가 각각 94와 141인지 확인한다. 128개·3 µs의 SG3 판정은 실패여야 한다.

## IP-NAND-BW-02

**[NAND-BW-02](../../index.html#sdd/NAND-BW-02) · Overlap reads across independent planes**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-02](../trace/IP-NAND-BW-02.md) → [V-NAND-BW-02](../trace/V-NAND-BW-02.md)

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY](../microarchitecture/MA-PROPOSED-SUPPLY.md#ip-nand-bw-02) (proposed)

**요구사항** 공유 버스와 래치의 점유를 모델에 반영한다. busy 대상 중복 소유와 불법 multi-plane 조합을 차단하고 다른 LUN은 진행시킨다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_cmd.sv`. 한 LUN을 정지시키고 독립·종속 주소를 혼합한다. 중복 명령 0건, 독립 경로 진행, 회복 후 응답 일치를 확인한다.

## IP-NAND-BW-03

**[NAND-BW-03](../../index.html#sdd/NAND-BW-03) · Measure all 16 channels at once**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-03](../trace/IP-NAND-BW-03.md) → [V-NAND-BW-03](../trace/V-NAND-BW-03.md)

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY](../microarchitecture/MA-PROPOSED-SUPPLY.md#ip-nand-bw-03) (proposed)

**요구사항** 동일 측정 구간에 16개 채널 각각 192 GB/s 이상, 합계 3,072 GB/s 이상이어야 한다. 헤더·패딩·재전송은 유효량에서 뺀다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_rd_port.sv`. 주소별 중복을 제거한 완료 바이트와 시간을 전 채널에서 기록한다. 한 채널이라도 미달하거나 데이터 오류가 있으면 실패다.

## IP-NAND-BW-04

**[NAND-BW-04](../../index.html#sdd/NAND-BW-04) · Check the supported speed grades**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-04](../trace/IP-NAND-BW-04.md) → [V-NAND-BW-04](../trace/V-NAND-BW-04.md)

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY](../microarchitecture/MA-PROPOSED-SUPPLY.md#ip-nand-bw-04) (proposed)

**요구사항** SG1·2·3의 최대 384·1,536·3,072 GB/s, x64 8·16·32 GT/s와 최대 8·16·16단의 조합을 검토한다. 512 GiB는 표 3의 구성 예시다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_mgt.sv`. 각 지원 등급을 읽고 유효·무효 요청을 교차한다. 미지원 조합을 성공으로 보고하지 않고 실효 속도와 구성 결과를 기록한다.

## IP-NAND-ECC-01

**[NAND-ECC-01](../../index.html#sdd/NAND-ECC-01) · Make room for error correction**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-01](../trace/IP-NAND-ECC-01.md) → [V-NAND-ECC-01](../trace/V-NAND-ECC-01.md)

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN](../microarchitecture/MA-PROPOSED-MARGIN.md#ip-nand-ecc-01) (proposed)

**요구사항** 현재 512→576 bit 부호를 64회 쓰면 4 KiB당 512 B가 추가된다. 메타데이터를 포함한 여유 공간 산정 후 부족한 형상은 차단한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf_ecc/bch_enc.sv`. 256 B와 512 B spare, 추가 메타데이터 0·1 B 경계에서 허용 조합만 쓰고 재독출한 데이터와 검사 비트를 대조한다.

## IP-NAND-ECC-02

**[NAND-ECC-02](../../index.html#sdd/NAND-ECC-02) · Compare BCH and LDPC on the same errors**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-02](../trace/IP-NAND-ECC-02.md) → [V-NAND-ECC-02](../trace/V-NAND-ECC-02.md)

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN](../microarchitecture/MA-PROPOSED-MARGIN.md#ip-nand-ecc-02) (proposed)

**요구사항** LDPC 채택 전 코드율·추가 판독·반복 상한·면적·소비 전력과 잔여 오류율을 기존 BCH와 같은 패턴에서 비교한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_ecc_dec.sv`. 동일한 오류 추적을 두 경로에 넣어 정정·미정정·오정정 수, 지연 분위수와 저장량을 기록한다. 목표 오류율과 신뢰수준 확정 전 채택을 보류한다.

## IP-NAND-ECC-03

**[NAND-ECC-03](../../index.html#sdd/NAND-ECC-03) · Keep retries on the same page version**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-03](../trace/IP-NAND-ECC-03.md) → [V-NAND-ECC-03](../trace/V-NAND-ECC-03.md)

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN](../microarchitecture/MA-PROPOSED-MARGIN.md#ip-nand-ecc-03) (proposed)

**요구사항** 자동 재시도는 같은 물리 복사본을 고정한다. 호스트 재시도 도중 세대가 바뀌면 새 레벨 0부터 시작하거나 명시적으로 무효화한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_rd_plane.sv`. 페이지 이동·재기록을 각 단계 사이에 주입한다. 64개 전송 단위 모두 같은 세대여야 하며 정상 페이지의 허위 UECC·퇴역은 0건이다.

## IP-NAND-ECC-04

**[NAND-ECC-04](../../index.html#sdd/NAND-ECC-04) · Tell firmware what to do after a read error**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-04](../trace/IP-NAND-ECC-04.md) → [V-NAND-ECC-04](../trace/V-NAND-ECC-04.md)

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN](../microarchitecture/MA-PROPOSED-MARGIN.md#ip-nand-ecc-04) (proposed)

**요구사항** 정정 경고, 추가 판독 필요, 복구 불가를 구분한다. 요청자·페이지·단계·경보를 기록하고 복구 불가 데이터를 사용하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_rd_port.sv`. 최종 단계 전후의 오류를 주입하고 읽기 0x4와 쓰기 0x4를 각각 디코딩한다. FW가 잘못된 값을 연산에 전달하면 실패다.

## IP-NAND-LIFE-01

**[NAND-LIFE-01](../../index.html#sdd/NAND-LIFE-01) · Refresh data before wear affects reads**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) → [V-NAND-LIFE-01](../trace/V-NAND-LIFE-01.md)

**Micro Architecture Planning** · [MA-PROPOSED-LIFE](../microarchitecture/MA-PROPOSED-LIFE.md#ip-nand-life-01) (proposed)

**요구사항** 온도·P/E·보존 시간·읽기 교란별 원시 오류 분포와 정정 후 오류를 기록하고 장치별 안전 한계보다 먼저 리프레시한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_blk.sv`. 새 블록과 마모 말기 블록에 고온 보존·반복 판독·인접 프로그램 부하를 가한다. 경보 선행과 데이터 무결성을 확인한다.

## IP-NAND-LIFE-02

**[NAND-LIFE-02](../../index.html#sdd/NAND-LIFE-02) · Preserve the map through power loss**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) → [V-NAND-LIFE-02](../trace/V-NAND-LIFE-02.md)

**Micro Architecture Planning** · [MA-PROPOSED-LIFE](../microarchitecture/MA-PROPOSED-LIFE.md#ip-nand-life-02) (proposed)

**요구사항** 불량 블록을 할당하지 않고 매핑 표 전환 중 전원이 끊겨도 마지막 유효 세대만 선택한다. 예비 소진은 호스트에 보고한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_boot.sv`. 데이터 기록·표 갱신·이전 블록 반환 직전에 전원을 차단한다. 중복 소유·미완료 데이터 노출 0건과 마지막 예비 경보를 확인한다.

## IP-NAND-LIFE-03

**[NAND-LIFE-03](../../index.html#sdd/NAND-LIFE-03) · Measure bandwidth after the stack warms up**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) → [V-NAND-LIFE-03](../trace/V-NAND-LIFE-03.md)

**Micro Architecture Planning** · [MA-PROPOSED-LIFE](../microarchitecture/MA-PROPOSED-LIFE.md#ip-nand-life-03) (proposed)

**요구사항** 같은 전력 경계에서 피크와 열 평형 후 처리량, 온도, 제한 시간, 유효 바이트당 에너지를 각각 기록한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_therm.sv`. ECC·리프레시·재시도를 켜고 임계값 상하를 왕복한다. 제한→복귀와 센서 오류 시 보호를 확인하며 열 평형에 도달하지 않으면 지속값을 승인하지 않는다.

## IP-NAND-LIFE-04

**[NAND-LIFE-04](../../index.html#sdd/NAND-LIFE-04) · Give firmware a clear health report**

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) → [V-NAND-LIFE-04](../trace/V-NAND-LIFE-04.md)

**Micro Architecture Planning** · [MA-PROPOSED-LIFE](../microarchitecture/MA-PROPOSED-LIFE.md#ip-nand-life-04) (proposed)

**요구사항** FW는 프로파일·형상·동작 등급·오류 통계를 기록한다. 미지원 모드, 재시도 소진, 열 제한 원인을 구분한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `sw/ctl/flash.c`. 부착·복구·리셋마다 레지스터를 재조회한다. ISTAT 처리 비트만 W1C로 지우고 TMON.CES의 W0C 이력을 별도 보존한다.

## IP-NAND-ONFI-01

**[NAND-ONFI-01](../../index.html#sdd/NAND-ONFI-01) · Check the device before enabling writes**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-01](../trace/IP-NAND-ONFI-01.md) → [V-NAND-ONFI-01](../trace/V-NAND-ONFI-01.md)

**Micro Architecture Planning** · [MA-PROPOSED-ONFI](../microarchitecture/MA-PROPOSED-ONFI.md#ip-nand-onfi-01) (proposed)

**요구사항** ONFI 경로는 서명, 지원 버전과 사본별 CRC를 검사하고 검증된 페이지에서 데이터·spare·LUN·블록 형상을 가져온다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_boot.sv`. 정상 사본과 손상 사본의 순서를 바꾼다. 유효 사본이 없거나 상충하면 쓰기와 소거가 한 번도 발행되지 않아야 한다.

## IP-NAND-ONFI-02

**[NAND-ONFI-02](../../index.html#sdd/NAND-ONFI-02) · Train at a speed both ends support**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-02](../trace/IP-NAND-ONFI-02.md) → [V-NAND-ONFI-02](../trace/V-NAND-ONFI-02.md)

**Micro Architecture Planning** · [MA-PROPOSED-ONFI](../microarchitecture/MA-PROPOSED-ONFI.md#ip-nand-onfi-02) (proposed)

**요구사항** 선택 PHY는 호스트와 장치의 지원 교집합에서 모드를 협상한다. 4,800 MT/s는 상한 시험점이며 구형 SLC에는 광고하지 않는다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. 지원 조합, 미지원 조합, 훈련 실패를 넣고 성공한 모드만 사용한다. x8 단일 버스의 4.8 GB/s 원시 상한을 유효량과 구분한다.

## IP-NAND-ONFI-03

**[NAND-ONFI-03](../../index.html#sdd/NAND-ONFI-03) · Compare interfaces in the same units**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-03](../trace/IP-NAND-ONFI-03.md) → [V-NAND-ONFI-03](../trace/V-NAND-ONFI-03.md)

**Micro Architecture Planning** · [MA-PROPOSED-ONFI](../microarchitecture/MA-PROPOSED-ONFI.md#ip-nand-onfi-03) (proposed)

**요구사항** ONFI, Toggle DDR 6.0과 HBF 내부 버스의 명령·단위·지원 표를 분리한다. 공개 G9 I/O 3.6 GB/s와 QLC 4.8 Gb/s를 코어 tR로 변환하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. 세 경로의 구성 ID를 교환해 호환되지 않는 명령이 거부되는지, 폭·단위가 없는 처리량 환산이 실패하는지 확인한다.

## IP-NAND-ONFI-04

**[NAND-ONFI-04](../../index.html#sdd/NAND-ONFI-04) · Check the ready signal at timing limits**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-04](../trace/IP-NAND-ONFI-04.md) → [V-NAND-ONFI-04](../trace/V-NAND-ONFI-04.md)

**Micro Architecture Planning** · [MA-PROPOSED-ONFI](../microarchitecture/MA-PROPOSED-ONFI.md#ip-nand-onfi-04) (proposed)

**요구사항** 선택 장치의 tR·tPROG·tBERS, R/B, 페이지 프로그램 순서와 중복 명령 제약을 형상별로 적용한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. 각 경계 전·후 한 사이클, 시간 초과, busy 중 reset, 역순 기록을 주입한다. 조기 성공과 무단 재발행은 0건이어야 한다.

## IP-NAND-REF-01

**[NAND-REF-01](../../index.html#sdd/NAND-REF-01) · Check basic operations with SkyHigh SLC**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-01](../trace/IP-NAND-REF-01.md) → [V-NAND-REF-01](../trace/V-NAND-REF-01.md)

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE](../microarchitecture/MA-PROPOSED-PROFILE.md#ip-nand-ref-01) (proposed)

**요구사항** x8 S34ML04G3의 4,096+256 B, 64페이지/블록, 2,048블록, 1 LUN과 단일 플레인 tR 대표 55 µs·최대 350 µs를 분리 저장한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. 모의 파라미터 페이지로 512 MiB를 복원하고 4 KiB+512 B 형식의 직접 쓰기 요청을 거부한다.

## IP-NAND-REF-02

**[NAND-REF-02](../../index.html#sdd/NAND-REF-02) · Check what a 321-layer TLC die can support**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-02](../trace/IP-NAND-REF-02.md) → [V-NAND-REF-02](../trace/V-NAND-REF-02.md)

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE](../microarchitecture/MA-PROPOSED-PROFILE.md#ip-nand-ref-02) (proposed)

**요구사항** 다이 용량을 SSD 용량과 구분한다. 321단 QLC를 다른 후보로 두며 TLC의 지연·ECC·전압을 QLC에 상속하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. 부품 ID와 셀 종류를 바꿔 잘못된 타이밍 표가 선택되지 않는지 검사한다. 미확정 항목은 비워 두고 실장 모드를 차단한다.

## IP-NAND-REF-03

**[NAND-REF-03](../../index.html#sdd/NAND-REF-03) · Measure the power cost of a 375-layer die**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-03](../trace/IP-NAND-REF-03.md) → [V-NAND-REF-03](../trace/V-NAND-REF-03.md)

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE](../microarchitecture/MA-PROPOSED-PROFILE.md#ip-nand-ref-03) (proposed)

**요구사항** 발표된 전 세대 대비 성능/W 2.5배는 개발 지표로만 기록한다. HBF 채택, 절대 pJ/bit와 tR은 독립 근거를 요구한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_therm.sv`. 같은 전압·온도·읽기 패턴과 측정 경계에서 두 세대의 유효 바이트/J를 측정하고 차이와 오차를 보고한다.

## IP-NAND-REF-04

**[NAND-REF-04](../../index.html#sdd/NAND-REF-04) · Explore a 3 µs read with XL-FLASH**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-04](../trace/IP-NAND-REF-04.md) → [V-NAND-REF-04](../trace/V-NAND-REF-04.md)

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE](../microarchitecture/MA-PROPOSED-PROFILE.md#ip-nand-ref-04) (proposed)

**요구사항** 프로토타입의 평균 읽기 3 µs를 비교점으로 둔다. 기존 제품군의 16-plane·4 KB와 Gen3의 형상, 평균 지연과 최악 tR을 섞지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `tb/hbf_boot/nand_full.sv`. Gen3 미공개 필드를 비운 채로 3 µs 민감도를 계산한다. 실측 판정에는 접근 단위·동시성·P50·P99·최대값을 요구한다.

## IP-NAND-REF-05

**[NAND-REF-05](../../index.html#sdd/NAND-REF-05) · Define what the HBF core die must deliver**

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-05](../trace/IP-NAND-REF-05.md) → [V-NAND-REF-05](../trace/V-NAND-REF-05.md)

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE](../microarchitecture/MA-PROPOSED-PROFILE.md#ip-nand-ref-05) (proposed)

**요구사항** 4 KiB 논리 페이지, 128개 독립 플레인/채널, tR 2 µs를 초기 가정으로 둔다. 실제 핀·래치·센스·상태·명령 중첩 계약을 버전으로 고정한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_cmd.sv`. 핀 수준 트레이스에서 요청마다 대상·반환 순서·busy 창을 외부 계약과 대조하고 잘못된 계약 버전의 기동을 거부한다.

## IP-nand-N01

**[nand/N01](../../index.html#sdd/nand/N01) · Route commands to the correct core channel**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N01](../trace/IP-nand-N01.md) → [V-nand-N01](../trace/V-nand-N01.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n01) (primary) · [MA-READ-SENSE](../microarchitecture/MA-READ-SENSE.md#ip-nand-n01) (shared)

**요구사항** 플레인 번호의 최하위 비트와 코어 채널이 일치하고 물리 행·레벨·명령 필드의 누락과 변조가 없어야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N01`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-SENSE` NAND 읽기 → `nand/N01`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 캐시 미스의 센스를 예약하고 센스 완료와 읽기 데이터 인출을 분리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L145](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L145)
- implementation · [rtl/hbf/hbf_cmd.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L162)
- implementation · [rtl/hbf/hbf_cmd.sv L227](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L227)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.every_cycle` · **pass** · 16플레인에서 두 채널에 연속 명령과 임의 혼합 트래픽을 보내 핀별 기대 큐와 비교한다.
- `all.traffic` · **pass** · 16플레인에서 두 채널에 연속 명령과 임의 혼합 트래픽을 보내 핀별 기대 큐와 비교한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N02

**[nand/N02](../../index.html#sdd/nand/N02) · Hold the command steady while stalled**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N02](../trace/IP-nand-N02.md) → [V-nand-N02](../trace/V-nand-N02.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n02) (primary) · [MA-TSV-DATA](../microarchitecture/MA-TSV-DATA.md#ip-nand-n02) (shared) · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-nand-n02) (shared)

**요구사항** valid가 올라간 뒤 ready까지 명령이 고정되며 수락한 명령은 한 번씩만 핀에 도착해야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N02`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DATA` 수직 신호 전달 → `nand/N02`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 두 코어 경로의 데이터·명령·리셋을 분리한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `nand/N02`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L182)
- implementation · [rtl/hbf/hbf_cmd.sv L199](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L199)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.held_back` · **pass** · 핀 수락과 보고 수락을 지연한 뒤 발행 순서와 잔여 큐를 비교한다.
- `all.traffic` · **pass** · 핀 수락과 보고 수락을 지연한 뒤 발행 순서와 잔여 큐를 비교한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N03

**[nand/N03](../../index.html#sdd/nand/N03) · Issue commands at the promised rate**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N03](../trace/IP-nand-N03.md) → [V-nand-N03](../trace/V-nand-N03.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n03) (primary)

**요구사항** 명령 경계에서 SENSE·DROP 지연은 3+MR_LAT, 소거는 2사이클이다. 독립 플레인은 코어 채널당 매 사이클 한 명령이 나와야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N03`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L137](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L137)
- implementation · [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.every_cycle` · **pass** · 룩업의 수락 시각과 출력 시각을 대조하고 연속 플레인 명령 간격을 계수한다.
- `all.one_by_one` · **pass** · 룩업의 수락 시각과 출력 시각을 대조하고 연속 플레인 명령 간격을 계수한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N04

**[nand/N04](../../index.html#sdd/nand/N04) · Make progress on writes and erases**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N04](../trace/IP-nand-N04.md) → [V-nand-N04](../trace/V-nand-N04.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n04) (primary) · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-nand-n04) (shared)

**요구사항** 읽기를 우선하되 대기 중인 프로그램·소거를 추월하는 읽기 횟수가 중재기 설정 한도를 넘지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N04`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `nand/N04`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L26)
- implementation · [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185)
- implementation · [rtl/hbf/hbf_cmd.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L196)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- E03 · Erase · 읽기가 계속돼도 대기 중인 소거가 무한 대기하지 않아야 한다. (pass)

**세부 수용 조건** 2/2 통과

- `all.never_shut_out` · **pass** · 연속 읽기 중 소거와 프로그램을 대기시키고 수락된 추월 명령 수와 최종 진행을 확인한다.
- `all.reads_first` · **pass** · 연속 읽기 중 소거와 프로그램을 대기시키고 수락된 추월 명령 수와 최종 진행을 확인한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N05

**[nand/N05](../../index.html#sdd/nand/N05) · Prevent a second command from claiming a busy plane**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N05](../trace/IP-nand-N05.md) → [V-nand-N05](../trace/V-nand-N05.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n05) (primary)

**요구사항** 어레이 명령 수락 직후부터 코어의 busy 응답이 도착할 때까지 같은 플레인을 다시 할당하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N05`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L244](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L244)
- implementation · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.reset_of_the_core_dies` · **pass** · 플레인별 진행 중 명령과 idle을 대조하고 OP_RESET 이후 남은 busy 표시를 검사한다.
- `all.traffic` · **pass** · 플레인별 진행 중 명령과 idle을 대조하고 OP_RESET 이후 남은 busy 표시를 검사한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N06

**[nand/N06](../../index.html#sdd/nand/N06) · Return each sensing result once**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N06](../trace/IP-nand-N06.md) → [V-nand-N06](../trace/V-nand-N06.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n06) (primary) · [MA-READ-SENSE](../microarchitecture/MA-READ-SENSE.md#ip-nand-n06) (shared)

**요구사항** SENSE 한 번마다 해당 물리 블록 보고가 한 번 나가며 수신 정체가 풀리면 대기 요청을 빠짐없이 처리한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N06`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-SENSE` NAND 읽기 → `nand/N06`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 캐시 미스의 센스를 예약하고 센스 완료와 읽기 데이터 인출을 분리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L183)
- implementation · [rtl/hbf/hbf_cmd.sv L194](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L194)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.every_cycle` · **pass** · 보고 포트를 멈춰 큐를 채운 뒤 재개하고 명령 수와 보고 수를 대조한다.
- `all.held_back` · **pass** · 보고 포트를 멈춰 큐를 채운 뒤 재개하고 명령 수와 보고 수를 대조한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N07

**[nand/N07](../../index.html#sdd/nand/N07) · Hand control from startup to normal operation**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N07](../trace/IP-nand-N07.md) → [V-nand-N07](../trace/V-nand-N07.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n07) (primary)

**요구사항** 유휴 경계에서 소유권이 바뀌면 부팅 전용 모드에서는 일반 읽기·쓰기를 수락하지 않고 데이터 소스가 뒤섞이지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N07`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/hbf/hbf_cmd.sv L143](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L143)
- implementation · [rtl/hbf/hbf_cmd.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L170)
- implementation · [rtl/hbf/hbf_cmd.sv L213](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L213)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `all.traffic` · **pass** · 혼합 트래픽의 유휴 지점에서 소유자를 반복 교체하고 명령·데이터 출처를 추적한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N08

**[nand/N08](../../index.html#sdd/nand/N08) · Resume work after the core resets**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N08](../trace/IP-nand-N08.md) → [V-nand-N08](../trace/V-nand-N08.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n08) (primary)

**요구사항** 리셋이 진행 중인 연산을 취소한 뒤 대기 플레인이 영구히 busy로 남지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N08`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_cmd.sv L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L247)
- implementation · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `all.reset_of_the_core_dies` · **pass** · 진행 중 리셋과 코어 재초기화를 주입하고 후속 트래픽의 종료를 검사한다.
- `all.resets` · **pass** · 진행 중 리셋과 코어 재초기화를 주입하고 후속 트래픽의 종료를 검사한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N09

**[nand/N09](../../index.html#sdd/nand/N09) · Isolate a plane that stops responding**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N09](../trace/IP-nand-N09.md) → [V-nand-N09](../trace/V-nand-N09.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-nand-n09) (primary)

**요구사항** 일반 서비스 중 하나의 플레인이 응답하지 않아도 승인된 타임아웃 안에 해당 요청만 명시적으로 종료하고 다른 플레인은 진행해야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `nand/N09`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)
- implementation · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

**세부 수용 조건** 0/1 통과

- `nand/N09/required` · **gap** · busy 고정과 늦은 완료를 주입해 영향 범위, 오류 보고, 재진입 시 중복을 확인한다.

**다음 조치 · 담당 제안 NAND 제어 RTL** 부팅 시 지연 검사는 있다. 일반 명령별 제한 시간과 격리 정책을 정해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N10

**[nand/N10](../../index.html#sdd/nand/N10) · Start each NAND die in the right order**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N10](../trace/IP-nand-N10.md) → [V-nand-N10](../trace/V-nand-N10.md)

**Micro Architecture Planning** · [MA-START](../microarchitecture/MA-START.md#ip-nand-n10) (primary)

**요구사항** 부팅 제어기가 코어 RESET과 초기화 절차를 거쳐 정상 구동으로 전환하며 이전 대기 명령이 복구를 막지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `nand/N10`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390)
- implementation · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `boot.first_start` · **pass** · 초기 매체와 명령 대기 중 재기동을 각각 실행해 초기화 순서와 run 도달을 확인한다.
- `boot.reset_beside_a_command` · **pass** · 초기 매체와 명령 대기 중 재기동을 각각 실행해 초기화 순서와 run 도달을 확인한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N11

**[nand/N11](../../index.html#sdd/nand/N11) · Build the first map from factory bad-block marks**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N11](../trace/IP-nand-N11.md) → [V-nand-N11](../trace/V-nand-N11.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n11) (primary)

**요구사항** 공장 불량 마크를 반영한 표를 만들고 초기 사본 두 개의 내용을 기준 표와 일치시킨다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N11`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L740](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L740)
- implementation · [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.first_start` · **pass** · 무작위 불량 마크가 있는 신규 장치에서 표와 저장 사본을 비트별로 대조한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N12

**[nand/N12](../../index.html#sdd/nand/N12) · Tell a clean shutdown from a power failure**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N12](../trace/IP-nand-N12.md) → [V-nand-N12](../trace/V-nand-N12.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n12) (primary)

**요구사항** 정상 종료 후 재기동하면 저장한 표와 유효 내용을 보존한다. 비정상 전원 상실 후에는 마지막 사본의 마모·불량 정보를 복원하며 무효 내용을 보장하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N12`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L376)
- implementation · [rtl/hbf/hbf_boot.sv L656](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L656)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.service` · **pass** · 정상 종료와 서비스 도중의 전원 차단에서 각각 복구한 상태를 참조 모델과 비교한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N13

**[nand/N13](../../index.html#sdd/nand/N13) · Keep a valid mapping across a warm reset**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N13](../trace/IP-nand-N13.md) → [V-nand-N13](../trace/V-nand-N13.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n13) (primary)

**요구사항** 서비스 중 웜 리셋으로 유효한 RAM 표가 이전 NAND 사본으로 되돌아가지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N13`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L429](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L429)
- implementation · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- `AON_KEPT` · +0x254 · RO · 표가 유지된 채널 비트맵이다.

**세부 수용 조건** 1/1 통과

- `boot.warm` · **pass** · 웜 리셋 전후의 복구 표와 run 이전 쓰기 이력을 대조한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N14

**[nand/N14](../../index.html#sdd/nand/N14) · Reject a map saved for another device layout**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N14](../trace/IP-nand-N14.md) → [V-nand-N14](../trace/V-nand-N14.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n14) (primary)

**요구사항** 버전 또는 형상이 다른 저장 표를 현재 장치에 적용하지 않고 외부 표 발견을 기록한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N14`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L694](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L694)
- implementation · [rtl/hbf/hbf_boot.sv L808](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L808)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.foreign` · **pass** · 다른 크기의 사본과 검사합 이상 사본을 주입해 적용 여부와 이벤트를 대조한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N15

**[nand/N15](../../index.html#sdd/nand/N15) · Ignore an incomplete shutdown record**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N15](../trace/IP-nand-N15.md) → [V-nand-N15](../trace/V-nand-N15.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n15) (primary)

**요구사항** 일부만 기록된 종료 사본을 정상 완료로 채택하지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N15`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- implementation · [rtl/hbf/hbf_boot.sv L599](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L599)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.half_a_stop` · **pass** · 사본 기록 중단 지점을 바꾸어 재기동 시 완전한 사본 선택과 safe 상태를 비교한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N16

**[nand/N16](../../index.html#sdd/nand/N16) · Handle a failed metadata write during boot**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N16](../trace/IP-nand-N16.md) → [V-nand-N16](../trace/V-nand-N16.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n16) (primary)

**요구사항** 사본 첫 페이지나 마지막 페이지의 프로그램 실패를 기록하고 결함 블록을 다시 사용하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N16`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L560](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L560)
- implementation · [rtl/hbf/hbf_boot.sv L584](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L584)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.program_fails` · **pass** · 각 위치에 실패를 주입하고 로그와 다음 사본의 대상 블록을 검사한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N17

**[nand/N17](../../index.html#sdd/nand/N17) · Retry a failed read of the boot table**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N17](../trace/IP-nand-N17.md) → [V-nand-N17](../trace/V-nand-N17.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n17) (primary)

**요구사항** 저장 표의 판독 레벨을 바꾸어 읽을 수 있는 사본을 복구하고 판독 실패를 정상 데이터로 채택하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N17`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_boot.sv L298](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L298)
- implementation · [rtl/hbf/hbf_boot.sv L446](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L446)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `boot.levels` · **pass** · 레벨별 오류를 주입하고 판독 순서와 복구된 표를 기준 사본과 대조한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N18

**[nand/N18](../../index.html#sdd/nand/N18) · Choose the newest valid copy after a counter wraps**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N18](../trace/IP-nand-N18.md) → [V-nand-N18](../trace/V-nand-N18.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n18) (primary)

**요구사항** 일련번호 순환 직전과 직후, 같은 번호와 다른 내용의 사본이 공존할 때 모호한 사본을 정상으로 복원하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N18`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- implementation · [rtl/hbf/hbf_boot.sv L724](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L724)

**세부 수용 조건** 0/1 통과

- `nand/N18/required` · **gap** · 두 사본의 순서·검사합·세대·전원 차단을 교차 주입하고 복구 결정을 기록한다.

**다음 조치 · 담당 제안 베이스 다이 부팅·검증** 검사합이 같다고 순환 경계의 최신성까지 보장되지는 않는다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N19

**[nand/N19](../../index.html#sdd/nand/N19) · Check the physical page and block layout**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N19](../trace/IP-nand-N19.md) → [V-nand-N19](../trace/V-nand-N19.md)

**Micro Architecture Planning** · [MA-CORE](../microarchitecture/MA-CORE.md#ip-nand-n19) (primary)

**요구사항** 제품 기본 형상에서 4 KiB 페이지, 블록당 1,024페이지, 채널당 128플레인의 첫·끝 주소가 서로 별칭 없이 일치한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-CORE` 코어 인터페이스 → `nand/N19`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 코어의 형상과 주소 범위 및 모델별 핀 계약을 지킨다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_base_die.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L20)
- implementation · [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 0/2 통과

- `nand.contents_and_code` · **gap** · 실물 형상표와 주소 디코더를 대조하고 모든 경계 앞뒤 주소에 다른 패턴을 기록해 읽는다.
- `nand.contents_from_a_file` · **gap** · 실물 형상표와 주소 디코더를 대조하고 모든 경계 앞뒤 주소에 다른 패턴을 기록해 읽는다.

**다음 조치 · 담당 제안 NAND 소자·모델** 현재 코어는 동작 모델이며 기존 패턴 시험은 축소 형상이다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N20

**[nand/N20](../../index.html#sdd/nand/N20) · Overlap sensing and data transfer safely**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N20](../trace/IP-nand-N20.md) → [V-nand-N20](../trace/V-nand-N20.md)

**Micro Architecture Planning** · [MA-READ-SENSE](../microarchitecture/MA-READ-SENSE.md#ip-nand-n20) (primary)

**요구사항** 같은 플레인의 앞 페이지가 출력되는 동안 다음 센스가 완료돼도 읽지 않은 래치를 덮지 않는다. 완료 시간은 제품별 tR 범위 안이어야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-SENSE` NAND 읽기 → `nand/N20`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 캐시 미스의 센스를 예약하고 센스 완료와 읽기 데이터 인출을 분리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [tb/hbf_boot/nand_full.sv L411](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L411)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- R07 · Read · 센스와 래치의 겹침을 확인하고 공급사 조건에서 tR을 입증한다. (gap)

- `DMA_T_READ` · 0x30000058 · RW · 읽기 예약 시간 설정이다.

**세부 수용 조건** 0/3 통과

- `misuse.misuse_5` · **gap** · 동일·다른 워드라인과 출력 지연을 조합해 소자 코너별 센스 시각과 데이터 순서를 기록한다.
- `misuse.misuse_7` · **gap** · 동일·다른 워드라인과 출력 지연을 조합해 소자 코너별 센스 시각과 데이터 순서를 기록한다.
- `nand.timing` · **gap** · 동일·다른 워드라인과 출력 지연을 조합해 소자 코너별 센스 시각과 데이터 순서를 기록한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 동일·다른 워드라인과 출력 지연을 조합해 소자 코너별 센스 시각과 데이터 순서를 기록한다.

## IP-nand-N21

**[nand/N21](../../index.html#sdd/nand/N21) · Honor program and erase timing**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N21](../trace/IP-nand-N21.md) → [V-nand-N21](../trace/V-nand-N21.md)

**Micro Architecture Planning** · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-nand-n21) (primary) · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-nand-n21) (shared)

**요구사항** 프로그램과 소거의 busy 구간 및 완료·실패 표시는 공급사 tPROG·tERS 한계 안에서 일치해야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `nand/N21`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `nand/N21`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [tb/hbf_boot/nand_full.sv L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L296)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- E06 · Erase · 대상 소거 후 판독과 비대상 보존을 확인하고 소자별 tERS를 입증한다. (gap)
- W10 · Write · 프로그램 후 판독한 데이터와 busy 시간을 확인하고 소자별 tPROG를 검증한다. (gap)

**FW** erase · `python3 tools/context.py nand/N21 --full`

- `DMA_T_ERASE` · 0x30000054 · RW · 소거 예약 시간 설정. 실측 매체 타이밍과 별도다.
- `DMA_T_PROG` · 0x30000050 · RW · 프로그램 예약 시간 설정. 실측 매체 타이밍과 별도다.

**세부 수용 조건** 0/3 통과

- `misuse.misuse_0` · **gap** · 수명 초기·말기와 전압·온도 경계의 실측 분포를 구하고 최악 지연까지 상태를 대조한다.
- `misuse.misuse_1` · **gap** · 수명 초기·말기와 전압·온도 경계의 실측 분포를 구하고 최악 지연까지 상태를 대조한다.
- `nand.program_and_erase` · **gap** · 수명 초기·말기와 전압·온도 경계의 실측 분포를 구하고 최악 지연까지 상태를 대조한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 수명 초기·말기와 전압·온도 경계의 실측 분포를 구하고 최악 지연까지 상태를 대조한다.

## IP-nand-N22

**[nand/N22](../../index.html#sdd/nand/N22) · Reject invalid page writes**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N22](../trace/IP-nand-N22.md) → [V-nand-N22](../trace/V-nand-N22.md)

**Micro Architecture Planning** · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-nand-n22) (primary) · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-nand-n22) (shared)

**요구사항** 미소거 페이지, 순서 역전, 데이터 부족 상태에서 물리 프로그램 명령이 수락되지 않아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `nand/N22`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `nand/N22`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)
- implementation · [tb/hbf_boot/nand_full.sv L472](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L472)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- W07 · Write · 미소거 페이지에 다시 쓰는 요청을 어레이까지 전달하지 않는다. (gap)

**세부 수용 조건** 0/3 통과

- `misuse.misuse_2` · **gap** · 각 위반을 컨트롤러 입구에 주입해 어레이 명령과 데이터의 무변화를 감시한다.
- `misuse.misuse_3` · **gap** · 각 위반을 컨트롤러 입구에 주입해 어레이 명령과 데이터의 무변화를 감시한다.
- `misuse.misuse_4` · **gap** · 각 위반을 컨트롤러 입구에 주입해 어레이 명령과 데이터의 무변화를 감시한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 모델은 위반을 검출한다. 실제 명령 차단의 종단 검증은 남아 있다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N23

**[nand/N23](../../index.html#sdd/nand/N23) · Keep factory-marked bad blocks out of service**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N23](../trace/IP-nand-N23.md) → [V-nand-N23](../trace/V-nand-N23.md)

**Micro Architecture Planning** · [MA-BLOCK](../microarchitecture/MA-BLOCK.md#ip-nand-n23) (primary) · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-nand-n23) (shared)

**요구사항** 마크된 블록은 호스트에 할당하지 않고 프로그램·소거하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-BLOCK` 블록 관리 → `nand/N23`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 공장 불량을 배제하고 예비 블록과 퇴역 정보를 유지한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `nand/N23`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153)
- implementation · [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

- E02 · Erase · 공장 불량 마크가 있는 블록은 소거 대상에서 제외한다. (pass)

**세부 수용 조건** 2/2 통과

- `boot.first_start` · **pass** · 공장 마크를 주입한 뒤 초기 표와 이후 할당 및 명령 이력을 대조한다.
- `clause/bad_blocks_560_2` · **pass** · Blocks that the maker has marked as bad are never programmed, erased or given to the host.

**다음 조치 · 담당 제안 NAND 소자·모델** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N24

**[nand/N24](../../index.html#sdd/nand/N24) · Recover after power fails during a write or erase**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N24](../trace/IP-nand-N24.md) → [V-nand-N24](../trace/V-nand-N24.md)

**Micro Architecture Planning** · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-nand-n24) (primary) · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-nand-n24) (shared) · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-nand-n24) (shared)

**요구사항** 중단된 페이지나 블록을 재사용하기 전 정상 상태를 재확인하며 불확실한 데이터를 유효하게 반환하지 않는다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `nand/N24`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `nand/N24`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `nand/N24`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- implementation · [tb/hbf_boot/nand_full.sv L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L296)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- E09 · Erase · 소거 중 전원이 끊긴 블록은 복구 전까지 프로그램에 쓰지 않는다. (gap)

**FW** erase · `python3 tools/context.py nand/N24 --full`

**세부 수용 조건** 0/3 통과

- `full.power_cut` · **gap** · 전압 강하 시점과 복구 속도를 바꾸어 중단 대상과 인접 블록을 재검사한다.
- `wrong69.misuse_3` · **gap** · 전압 강하 시점과 복구 속도를 바꾸어 중단 대상과 인접 블록을 재검사한다.
- `wrong69.misuse_4` · **gap** · 전압 강하 시점과 복구 속도를 바꾸어 중단 대상과 인접 블록을 재검사한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 모델상 전원 차단과 재기록 위반을 확인했다. 소자별 부분 프로그램 특성은 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N25

**[nand/N25](../../index.html#sdd/nand/N25) · Reject addresses outside the flash array**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N25](../trace/IP-nand-N25.md) → [V-nand-N25](../trace/V-nand-N25.md)

**Micro Architecture Planning** · [MA-CORE](../microarchitecture/MA-CORE.md#ip-nand-n25) (primary)

**요구사항** 물리 블록 수가 2의 거듭제곱이 아닌 형상에서도 마지막 유효 주소만 허용하고 초과 주소는 다른 블록으로 접히지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-CORE` 코어 인터페이스 → `nand/N25`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 코어의 형상과 주소 범위 및 모델별 핀 계약을 지킨다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)
- implementation · [tb/hbf_boot/nand_full.sv L472](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L472)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 0/1 통과

- `wrong69.misuse_5` · **gap** · NBLK=69에서 68·69·100·127을 구동해 컨트롤러와 모델 양단의 허용·차단을 비교한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 모델에서 100번 초과 검출만 확인했다. 기본 128블록에서는 100번이 정상이다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N26

**[nand/N26](../../index.html#sdd/nand/N26) · Restore the original data after scrambling**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N26](../trace/IP-nand-N26.md) → [V-nand-N26](../trace/V-nand-N26.md)

**Micro Architecture Planning** · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-nand-n26) (primary)

**요구사항** 기록 시 스크램블 뒤 ECC를 적용하고 판독 시 역순으로 처리해 페이지·플레인·워드별 원본을 복원한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `nand/N26`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- implementation · [rtl/hbf/hbf_scr.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_scr.sv#L1)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 0/2 통과

- `nand.contents_and_code` · **gap** · 독립 계산한 코드워드와 실경로 저장 비트를 비교하고 판독 원본을 대조한다.
- `scr.scrambled` · **gap** · 독립 계산한 코드워드와 실경로 저장 비트를 비교하고 판독 원본을 대조한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 기준 패턴은 모델에서 확인했다. 실제 저장 경로와 전체 형상 비교가 남았다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N27

**[nand/N27](../../index.html#sdd/nand/N27) · Keep both NAND models consistent at the pins**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N27](../trace/IP-nand-N27.md) → [V-nand-N27](../trace/V-nand-N27.md)

**Micro Architecture Planning** · [MA-CORE](../microarchitecture/MA-CORE.md#ip-nand-n27) (primary)

**요구사항** 지원하는 코어 다이 리비전 간에 정상 명령의 핀 의미와 타이밍이 계약에 일치해야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-CORE` 코어 인터페이스 → `nand/N27`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 코어의 형상과 주소 범위 및 모델별 핀 계약을 지킨다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [tb/hbf_boot/test_nand_pair.py L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/test_nand_pair.py#L28)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 0/1 통과

- `pair.same_pins` · **gap** · 두 모델의 공통 모드 핀 파형과 각 리비전 공급사 골든 벡터를 사이클별로 대조한다.

**다음 조치 · 담당 제안 NAND 소자·모델** 두 모델의 공통 모드 핀 파형과 각 리비전 공급사 골든 벡터를 사이클별로 대조한다.

## IP-nand-N28

**[nand/N28](../../index.html#sdd/nand/N28) · Find the limit of error correction**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N28](../trace/IP-nand-N28.md) → [V-nand-N28](../trace/V-nand-N28.md)

**Micro Architecture Planning** · [MA-READ-ECC](../microarchitecture/MA-READ-ECC.md#ip-nand-n28) (primary) · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n28) (shared)

**요구사항** 64 B 워드에서 정정 범위인 6셀 이내 오류는 원본으로 복구하고 최종 정정 불가 판정이면 0x4로 응답하며 데이터를 숨긴다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-ECC` 오류 정정 → `nand/N28`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 정정 범위와 최종 오류를 구분하고 반환할 데이터와 경고를 함께 결정한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N28`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- implementation · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- R09 · Read · 64 B 워드당 6셀 이내 오류에서 원본을 복원한다. (pass)

**FW** read · `python3 tools/context.py nand/N28 --full`

**세부 수용 조건** 2/2 통과

- `clause/ecc_2341` · **pass** · A word that cannot be corrected is answered with 0x4, and its data are not shown.
- `clause/ecc_695` · **pass** · Up to 6 wrong cells in a stored word of 64 bytes are corrected and the host gets the right data.

**다음 조치 · 담당 제안 ECC·읽기 경로** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N29

**[nand/N29](../../index.html#sdd/nand/N29) · Coordinate retries between the host and device**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N29](../trace/IP-nand-N29.md) → [V-nand-N29](../trace/V-nand-N29.md)

**Micro Architecture Planning** · [MA-READ-RETRY](../microarchitecture/MA-READ-RETRY.md#ip-nand-n29) (primary)

**요구사항** 일반 판독에서는 자동 모드가 중간 0x6을 숨기고 호스트 모드는 다음 단계를 지정한다. 마지막 단계의 실패는 0x4다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-RETRY` 읽기 복구 → `nand/N29`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 레벨별 판독 재시도 중 물리 매핑이 바뀌어도 같은 논리 요청에 응답한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 9건

- implementation · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- implementation · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- R10 · Read · 자동 모드는 호스트에 중간 재시도 코드를 노출하지 않는다. (pass)

**세부 수용 조건** 4/4 통과

- `clause/retry_2226_2` · **pass** · The base die repeats by itself when it is set so, and the host never sees 0x6.
- `clause/retry_2226_3` · **pass** · The host chooses with a register who repeats, and how many stages there are.
- `clause/retry_2341` · **pass** · When the last stage has failed the answer is 0x4.
- `clause/retry_2380` · **pass** · 0x6 names the stage with which the host shall read again.

**다음 조치 · 담당 제안 ECC·읽기 경로** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N30

**[nand/N30](../../index.html#sdd/nand/N30) · Read the right copy when a page moves**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N30](../trace/IP-nand-N30.md) → [V-nand-N30](../trace/V-nand-N30.md)

**Micro Architecture Planning** · [MA-READ-RETRY](../microarchitecture/MA-READ-RETRY.md#ip-nand-n30) (primary) · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-nand-n30) (shared)

**요구사항** 재시도 도중 페이지가 이동해도 새 블록의 정상 페이지를 유실로 잘못 보고하거나 다른 세대의 데이터를 반환하지 않는다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-RETRY` 읽기 복구 → `nand/N30`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 레벨별 판독 재시도 중 물리 매핑이 바뀌어도 같은 논리 요청에 응답한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `nand/N30`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**구현** partial · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72)
- implementation · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

**연결된 결함** finding/own.2

- R11 · Read · 페이지 이동 중에도 같은 논리 페이지를 재시도해 오판과 데이터 혼선을 막는다. (blocked)

**FW** read · `python3 tools/context.py nand/N30 --full`

**세부 수용 조건** 0/2 통과

- `clause/ecc_2380` · **blocked** · If the read level does not fit, the base die reads the page again at other levels, or tells the host with 0x6 which stage to ask for next.
- `clause/read_status_2335` · **blocked** · 0x4 when a page can not be corrected; information 1 if the block was read more often than the limit, else 2.

**다음 조치 · 담당 제안 ECC·읽기 경로** 문장별 근거 · need/ecc · finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses 해소 후 관련 조건을 다시 판정한다.

## IP-nand-N31

**[nand/N31](../../index.html#sdd/nand/N31) · Warn when a read needs substantial correction**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N31](../trace/IP-nand-N31.md) → [V-nand-N31](../trace/V-nand-N31.md)

**Micro Architecture Planning** · [MA-READ-ECC](../microarchitecture/MA-READ-ECC.md#ip-nand-n31) (primary)

**요구사항** 정정은 성공했으나 셀 오류 수가 경고 기준을 넘으면 0x5 정보 2와 올바른 데이터를 함께 반환한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-ECC` 오류 정정 → `nand/N31`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 정정 범위와 최종 오류를 구분하고 반환할 데이터와 경고를 함께 결정한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- implementation · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

**세부 수용 조건** 1/1 통과

- `clause/ecc_2352` · **pass** · Data that needed many corrections are answered with 0x5, info 2, and are valid.

**다음 조치 · 담당 제안 ECC·읽기 경로** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N32

**[nand/N32](../../index.html#sdd/nand/N32) · Measure how wear and heat affect cell errors**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N32](../trace/IP-nand-N32.md) → [V-nand-N32](../trace/V-nand-N32.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n32) (primary)

**요구사항** 공급사 측정 분포와 비교해 마모·보존시간·온도별 오류 꼬리와 레벨 이동이 승인 오차 안에 들어야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N32`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [tb/hbf_boot/nand_full.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L26)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 0/2 통과

- `nand.moved_levels` · **gap** · 로트별 원시 오류 히스토그램과 상관 오류를 측정하고 모델과 비교한다.
- `nand.raw_errors` · **gap** · 로트별 원시 오류 히스토그램과 상관 오류를 측정하고 모델과 비교한다.

**다음 조치 · 담당 제안 ECC·읽기 경로** 로트별 원시 오류 히스토그램과 상관 오류를 측정하고 모델과 비교한다.

## IP-nand-N33

**[nand/N33](../../index.html#sdd/nand/N33) · Measure errors that remain after correction**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N33](../trace/IP-nand-N33.md) → [V-nand-N33](../trace/V-nand-N33.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n33) (primary) · [MA-READ-ECC](../microarchitecture/MA-READ-ECC.md#ip-nand-n33) (shared)

**요구사항** 표 33의 UBER 10⁻¹⁶ 목표에 대해 승인된 시험 조건과 신뢰수준에서 상한을 입증한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N33`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-ECC` 오류 정정 → `nand/N33`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 정정 범위와 최종 오류를 구분하고 반환할 데이터와 경고를 함께 결정한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)

**세부 수용 조건** 0/1 통과

- `clause/ecc_4617` · **weak** · Not more than 1 wrong bit in 10^16 reaches the host unnoticed or uncorrected, with data 24 hours old at 85 C.

**다음 조치 · 담당 제안 ECC·읽기 경로** 전송 비트 수와 미검출·복구 불가 비트 수, 가속 모델, 신뢰 상한과 대표 로트를 제출한다.

## IP-nand-N34

**[nand/N34](../../index.html#sdd/nand/N34) · Limit the impact of a failed program operation**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N34](../trace/IP-nand-N34.md) → [V-nand-N34](../trace/V-nand-N34.md)

**Micro Architecture Planning** · [MA-WR-RESP](../microarchitecture/MA-WR-RESP.md#ip-nand-n34) (primary)

**요구사항** 실패 페이지의 명령은 0x7, 대기 후속 페이지는 0x6 정보 2다. 이전 페이지와 다른 블록의 데이터가 보존돼야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-RESP` 쓰기 완료·복구 → `nand/N34`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 프로그램 성공과 실패를 구분하고 원 요청별로 한 번만 완료하거나 블록 교체로 복구한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384)
- implementation · [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

- W11 · Write · 프로그램 실패 페이지에 속한 모든 명령에 0x7을 반환한다. (pass)

**세부 수용 조건** 4/4 통과

- `clause/program_fail_2498` · **pass** · When a program fails all commands of the page get 0x7.
- `clause/program_fail_2502` · **pass** · All later pages of the block get 0x6 with information 2 until page 0 comes again.
- `clause/program_fail_5177` · **pass** · Other blocks are not harmed by a failure.
- `clause/program_fail_5202` · **pass** · The pages before the failure can still be read.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N35

**[nand/N35](../../index.html#sdd/nand/N35) · Replace a failed block and handle the last spare**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N35](../trace/IP-nand-N35.md) → [V-nand-N35](../trace/V-nand-N35.md)

**Micro Architecture Planning** · [MA-WR-RESP](../microarchitecture/MA-WR-RESP.md#ip-nand-n35) (primary) · [MA-BLOCK](../microarchitecture/MA-BLOCK.md#ip-nand-n35) (shared)

**요구사항** 여유가 있으면 물리 블록을 대체하고 페이지 0부터 다시 쓴다. 소진 시 0x8 정보 1, 이후 접근은 0x1이다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-RESP` 쓰기 완료·복구 → `nand/N35`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 프로그램 성공과 실패를 구분하고 원 요청별로 한 번만 완료하거나 블록 교체로 복구한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-BLOCK` 블록 관리 → `nand/N35`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 공장 불량을 배제하고 예비 블록과 퇴역 정보를 유지한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- implementation · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

- E08 · Erase · 사용 가능한 예비 블록이 있으면 실패 블록을 대체한다. (pass)

**FW** write · `python3 tools/context.py nand/N35 --full`

**세부 수용 조건** 4/4 통과

- `clause/program_fail_2509` · **pass** · The host starts again with page 0, and the block then lies on another physical block.
- `clause/program_fail_2519` · **pass** · When no block is left page 0 gets 0x8 with information 1.
- `clause/program_fail_2529` · **pass** · The host does not notice a failed erase as long as another block is left.
- `clause/program_fail_2531` · **pass** · From then on all commands to this block get 0x1.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N36

**[nand/N36](../../index.html#sdd/nand/N36) · Warn when only one spare block remains**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N36](../trace/IP-nand-N36.md) → [V-nand-N36](../trace/V-nand-N36.md)

**Micro Architecture Planning** · [MA-BLOCK](../microarchitecture/MA-BLOCK.md#ip-nand-n36) (primary) · [MA-WR-RESP](../microarchitecture/MA-WR-RESP.md#ip-nand-n36) (shared)

**요구사항** 각 플레인의 마지막 예비 블록 사용 시 용량 감소 전에 해당 플레인의 로그와 인터럽트가 정확히 한 번 발생한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-BLOCK` 블록 관리 → `nand/N36`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 공장 불량을 배제하고 예비 블록과 퇴역 정보를 유지한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-RESP` 쓰기 완료·복구 → `nand/N36`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 프로그램 성공과 실패를 구분하고 원 요청별로 한 번만 완료하거나 블록 교체로 복구한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- implementation · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)

**세부 수용 조건** 0/1 통과

- `clause/bad_blocks_2529_2` · **weak** · The host is warned before the capacity shrinks: event and interrupt when a plane has used its last spare block, and the register SPARE.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 기존 문장은 경보의 시험 강도가 부족하다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N37

**[nand/N37](../../index.html#sdd/nand/N37) · Change the wear-leveling policy safely**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N37](../trace/IP-nand-N37.md) → [V-nand-N37](../trace/V-nand-N37.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-nand-n37) (primary)

**요구사항** 자동 모드는 최소 소거 횟수의 가용 블록을 고르고 호스트 모드는 지정 블록을 유지한다. 예약 모드는 거부한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `nand/N37`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- implementation · [rtl/hbf/hbf_blk_eng.sv L955](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L955)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 3/3 통과

- `clause/wear_3067` · **pass** · The reserved values of WLS (00 and 11) are not taken over.
- `clause/wear_3069` · **pass** · With BLKCFG.WLS = 01 every rewrite of a block takes the free block of the plane that has been erased least.
- `clause/wear_3071` · **pass** · With BLKCFG.WLS = 10 a block of the host stays in its physical block, the host levels the wear.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N38

**[nand/N38](../../index.html#sdd/nand/N38) · Report erase counts and lifetime limits**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N38](../trace/IP-nand-N38.md) → [V-nand-N38](../trace/V-nand-N38.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-nand-n38) (primary)

**요구사항** 0x144는 정격 MAXPEC, 0x148은 현재 AVGPEC를 표시한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `nand/N38`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280)
- implementation · [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 2/2 통과

- `clause/wear_3295` · **pass** · MAXPEC shows the rated number of program/erase cycles and cannot be written.
- `clause/wear_3304` · **pass** · AVGPEC shows the average number of cycles over all blocks of the channel, so the host can compare it with MAXPEC.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N39

**[nand/N39](../../index.html#sdd/nand/N39) · Refresh a block before repeated reads damage it**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N39](../trace/IP-nand-N39.md) → [V-nand-N39](../trace/V-nand-N39.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-nand-n39) (primary)

**요구사항** 센스마다 해당 블록을 한 번 증가시키고 재기록하면 초기화한다. 호스트 조회 값과 한계 초과 표시는 이력과 일치해야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `nand/N39`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 11건

- implementation · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- implementation · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- R08 · Read · 물리 블록마다 SENSE 한 번을 정확히 한 번 계수한다. (pass)

**FW** care · `python3 tools/context.py nand/N39 --full`

- `LINK_REFRESH` · 0x30104008 · RO · 리프레시가 필요한 마지막 페이지와 상태다.

**세부 수용 조건** 4/4 통과

- `clause/read_count_5004` · **pass** · When a block has been written anew its count starts at 0 again.
- `clause/read_count_5006` · **pass** · The host can read the read count of every block with a command (here register 0x10000 + 8 x block).
- `clause/read_count_5007` · **pass** · The host is told in the status that a block has been read too often: 0x5 info 1 with good data, 0x4 info 1 if the word is lost.
- `clause/read_count_702_2` · **pass** · Every sense of a page counts 1 for the physical block that was read, also at the end of the scale and with reads of all planes at once.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-nand-N40

**[nand/N40](../../index.html#sdd/nand/N40) · Retain data at high temperature**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N40](../trace/IP-nand-N40.md) → [V-nand-N40](../trace/V-nand-N40.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n40) (primary)

**요구사항** 전원 인가 상태 85°C에서 24시간 보존 후 규정 데이터를 복구하고 오류 기준을 충족한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N40`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `nand/N40/required` · **gap** · 초기 및 마모 시료에 패턴을 기록하고 온도·전원·유지 시간을 기록한 뒤 전수 판독한다.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 초기 및 마모 시료에 패턴을 기록하고 온도·전원·유지 시간을 기록한 뒤 전수 판독한다.

## IP-nand-N41

**[nand/N41](../../index.html#sdd/nand/N41) · Publish the retention limit after power loss**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N41](../trace/IP-nand-N41.md) → [V-nand-N41](../trace/V-nand-N41.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n41) (primary)

**요구사항** 전원 차단 보장 시간이 명확해야 하며 보장 밖에서 검증되지 않은 이전 내용을 정상 사용하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N41`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**세부 수용 조건** 0/1 통과

- `nand/N41/required` · **gap** · 공급사 한계 전후에 전원을 복구하고 이미지 무결성 및 재적재 동작을 확인한다.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 전원 인가 24시간을 전원 차단 보장으로 사용하지 않는다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N42

**[nand/N42](../../index.html#sdd/nand/N42) · Notify the host as the device wears out**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N42](../trace/IP-nand-N42.md) → [V-nand-N42](../trace/V-nand-N42.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-nand-n42) (primary)

**요구사항** 10년 또는 내구성 지표 100% 중 먼저 도달하는 조건을 추적하고 한계 접근 전에 호스트가 승인된 보전 조치를 수행한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `nand/N42`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280)
- implementation · [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)

**세부 수용 조건** 0/1 통과

- `nand/N42/required` · **gap** · 실제 워크로드의 쓰기 증폭을 반영해 수명을 추산하고 경계에서 경보·교체 절차를 시험한다.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 레지스터는 있다. 제품별 내구성, 연령 정보와 호스트 정책은 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N43

**[nand/N43](../../index.html#sdd/nand/N43) · Allow enough time to recover from read disturb**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N43](../trace/IP-nand-N43.md) → [V-nand-N43](../trace/V-nand-N43.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n43) (primary)

**요구사항** 제품별 교란 허용 횟수에 도달하기 전에 정상 및 혼잡 부하에서 리프레시가 완료돼야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N43`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- implementation · [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)

**세부 수용 조건** 0/1 통과

- `nand/N43/required` · **gap** · 집중 읽기와 인접 워드라인 관찰을 병행해 한계와 경보 이후 최악 대기시간을 비교한다.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 카운터는 있다. 공급사 교란 곡선과 최악 부하 여유가 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-nand-N44

**[nand/N44](../../index.html#sdd/nand/N44) · Protect adjacent cells during programming**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N44](../trace/IP-nand-N44.md) → [V-nand-N44](../trace/V-nand-N44.md)

**Micro Architecture Planning** · [MA-MEDIA](../microarchitecture/MA-MEDIA.md#ip-nand-n44) (primary)

**요구사항** 인접 워드라인과 플레인에 반복 기록한 후 피해 페이지의 오류가 승인 한계를 넘지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-MEDIA` 매체 신뢰성 → `nand/N44`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 소자별 온도·수명·보존·교란 조건에서 오류 한계를 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `nand/N44/required` · **gap** · 최악 패턴과 인접 페이지 교차 기록으로 마모·온도별 변화량을 실측한다.

**다음 조치 · 담당 제안 플래시 관리·신뢰성** 최악 패턴과 인접 페이지 교차 기록으로 마모·온도별 변화량을 실측한다.

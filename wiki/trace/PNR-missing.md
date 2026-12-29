# Physical target pending

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md) · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md) · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md) · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md) · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md) · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`PNR-missing` · [Guide](../guide.md) · [Design status](../../index.html)

No physical block or routing result has been assigned yet.

This work needs its own review outside the block layout flow.

## 설계 기록 · missing

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

해당 기능에 대해 확정한 물리 블록이나 배선 결과가 없다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [ucie/3366.1](IP-ucie-3366.1.md) | Sync 메시지 | absent | [gap](V-ucie-3366.1.md) |
| [ucie/3366.2](IP-ucie-3366.2.md) | 8비트 SYNC | absent | [gap](V-ucie-3366.2.md) |
| [ucie/3366.3](IP-ucie-3366.3.md) | 9비트 USER | partial | [gap](V-ucie-3366.3.md) |
| [ucie/3366.4](IP-ucie-3366.4.md) | 14비트 ID | partial | [gap](V-ucie-3366.4.md) |
| [ucie/3366.5](IP-ucie-3366.5.md) | Error 메시지 | absent | [gap](V-ucie-3366.5.md) |
| [tsv/T04](IP-tsv-T04.md) | 베이스·코어 사이 불량 TSV 위치 검출 | absent | [gap](V-tsv-T04.md) |
| [tsv/T05](IP-tsv-T05.md) | 단선과 고정값 고장 검출 | absent | [gap](V-tsv-T05.md) |
| [tsv/T06](IP-tsv-T06.md) | 인접 TSV 브리지 검출 | absent | [gap](V-tsv-T06.md) |
| [tsv/T07](IP-tsv-T07.md) | 간헐 불량선 검출 민감도 | absent | [gap](V-tsv-T07.md) |
| [tsv/T08](IP-tsv-T08.md) | 진단 제어선 이중화 | absent | [gap](V-tsv-T08.md) |
| [tsv/T09](IP-tsv-T09.md) | 코어 다이 루프백 | absent | [gap](V-tsv-T09.md) |
| [need/tsv](IP-hbf-tsv.md) | 불량 수직 연결 검출과 예비선 전환 | deferred | [deferred](V-hbf-tsv.md) |
| [tsv/T10](IP-tsv-T10.md) | 불량선과 예비선의 대응표 | absent | [gap](V-tsv-T10.md) |
| [tsv/T11](IP-tsv-T11.md) | 32개 신호당 예비선 한 개 배정 | absent | [gap](V-tsv-T11.md) |
| [tsv/T12](IP-tsv-T12.md) | 시프트 복구의 양단 일치 | absent | [gap](V-tsv-T12.md) |
| [tsv/T13](IP-tsv-T13.md) | 그룹 내 복수 불량 시 안전 정지 | absent | [gap](V-tsv-T13.md) |
| [tsv/T14](IP-tsv-T14.md) | 그룹 간 복구 독립성 | absent | [gap](V-tsv-T14.md) |
| [tsv/T15](IP-tsv-T15.md) | 전원 인가 시 복구 표 선적용 | absent | [gap](V-tsv-T15.md) |
| [tsv/T16](IP-tsv-T16.md) | 복구 표 자체의 부팅 의존성 | unknown | [gap](V-tsv-T16.md) |
| [tsv/T17](IP-tsv-T17.md) | 복구 표 갱신의 원자성 | unknown | [gap](V-tsv-T17.md) |
| [tsv/T18](IP-tsv-T18.md) | 수리 후 처리량과 배선 지연 | absent | [gap](V-tsv-T18.md) |
| [tsv/T19](IP-tsv-T19.md) | HS_REP_CAP 능력 조회 | absent | [gap](V-tsv-T19.md) |
| [tsv/T20](IP-tsv-T20.md) | SELF_REP 수리 실행 | absent | [gap](V-tsv-T20.md) |
| [tsv/T21](IP-tsv-T21.md) | SELF_REP_RESULTS 판독 | absent | [gap](V-tsv-T21.md) |
| [tsv/T22](IP-tsv-T22.md) | 기동·ADMIN·자가수리의 공통 진단 | absent | [gap](V-tsv-T22.md) |
| [sys/S15](IP-sys-S15.md) | IEEE 1500 명령 선택과 채널 격리 | absent | [gap](V-sys-S15.md) |
| [sys/S16](IP-sys-S16.md) | DA 접근 잠금 유지 | full | [pass](V-sys-S16.md) |
| [sys/S17](IP-sys-S17.md) | DA 비활성 조건에서 우회 접근 차단 | partial | [gap](V-sys-S17.md) |
| [sys/S18](IP-sys-S18.md) | 파괴성 자가시험의 실행 승인과 배타성 | absent | [gap](V-sys-S18.md) |
| [sys/S19](IP-sys-S19.md) | 범위 지정 기록·판독 자가시험 | absent | [gap](V-sys-S19.md) |
| [sys/S20](IP-sys-S20.md) | 비파괴 읽기 상태 검사 | absent | [gap](V-sys-S20.md) |
| [sys/S21](IP-sys-S21.md) | 자가시험 무응답 복구 | absent | [gap](V-sys-S21.md) |
| [sys/S22](IP-sys-S22.md) | 검증되지 않은 펌웨어의 활성화 방지 | absent | [gap](V-sys-S22.md) |
| [sys/S23](IP-sys-S23.md) | 출하 후 디버그 권한 전환 | unknown | [gap](V-sys-S23.md) |
| [sys/S24](IP-sys-S24.md) | 전원 차단 후 모델 데이터 보호 | unknown | [gap](V-sys-S24.md) |

## 신규 조건 · unallocated

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ONFI-01](IP-NAND-ONFI-01.md) | 부팅 시 장치 식별 | unassessed | [시험 예정](V-NAND-ONFI-01.md) |
| [NAND-ONFI-02](IP-NAND-ONFI-02.md) | ONFI 6.0 고속 모드 | unassessed | [조건부](V-NAND-ONFI-02.md) |
| [NAND-ONFI-03](IP-NAND-ONFI-03.md) | 경로와 처리량 단위 분리 | unassessed | [시험 예정](V-NAND-ONFI-03.md) |
| [NAND-ECC-02](IP-NAND-ECC-02.md) | BCH와 LDPC 선택 평가 | unassessed | [조건부](V-NAND-ECC-02.md) |
| [UCIE-AOUERR](IP-UCIE-AOUERR.md) | AoU 오류 메시지 책임 | unassessed | [차단](V-UCIE-AOUERR.md) |

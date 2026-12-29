# Optional feature

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md) · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md) · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md) · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md) · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`PNR-optional` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm the product scope and implementation before planning the layout.

This work needs its own review outside the block layout flow.

## 설계 기록 · optional

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

보류 기능이다. 범위 확정과 구현 근거가 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/scratchpad](IP-hbf-scratchpad.md) | 베이스 다이의 스크래치패드 | deferred | [deferred](V-hbf-scratchpad.md) |
| [need/admin_bist](IP-hbf-admin_bist.md) | 내장 자가 시험 | deferred | [deferred](V-hbf-admin_bist.md) |
| [need/test_ports](IP-hbf-test_ports.md) | IEEE 1500과 직접 접근 시험 포트 | deferred | [deferred](V-hbf-test_ports.md) |
| [need/firmware](IP-hbf-firmware.md) | 펌웨어 다운로드 | deferred | [deferred](V-hbf-firmware.md) |
| [need/security](IP-hbf-security.md) | 암호화와 기동 시 소거 | deferred | [deferred](V-hbf-security.md) |

## 신규 조건 · unallocated

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [UCIE-MGMT](IP-UCIE-MGMT.md) | 관리 프로토콜과 UDA 선택 | unassessed | [조건부](V-UCIE-MGMT.md) |
| [UCIE-POWER](IP-UCIE-POWER.md) | 고속 제한과 비상 종료 선택 | unassessed | [조건부](V-UCIE-POWER.md) |
| [UCIE-ENUM](IP-UCIE-ENUM.md) | 선택 열거·인터럽트와 UEDT | unassessed | [조건부](V-UCIE-ENUM.md) |
| [UCIE-SCOPE](IP-UCIE-SCOPE.md) | 비채택 구성의 광고 차단 | unassessed | [시험 예정](V-UCIE-SCOPE.md) |

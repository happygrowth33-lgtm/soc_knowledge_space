# Boot and recovery

`SS-BOOT` · [Guide](../guide.md) · [Design status](../../index.html)

Apply the factory defect map and load the latest complete mapping table after a power loss.

SoC requirement · [SOC-03](SOC-03.md)

| Requirement | Review |
| --- | --- |
| [Prepare the flash before serving requests](IP-hbf-nand_init.md) | [Needs evidence](V-hbf-nand_init.md) |
| [Save the mapping before shutdown](IP-hbf-stop.md) | [Needs evidence](V-hbf-stop.md) |
| [Start each NAND die in the right order](IP-nand-N10.md) | [Passed](V-nand-N10.md) |
| [Build the first map from factory bad-block marks](IP-nand-N11.md) | [Passed](V-nand-N11.md) |
| [Tell a clean shutdown from a power failure](IP-nand-N12.md) | [Passed](V-nand-N12.md) |
| [Keep a valid mapping across a warm reset](IP-nand-N13.md) | [Passed](V-nand-N13.md) |
| [Reject a map saved for another device layout](IP-nand-N14.md) | [Passed](V-nand-N14.md) |
| [Ignore an incomplete shutdown record](IP-nand-N15.md) | [Passed](V-nand-N15.md) |
| [Handle a failed metadata write during boot](IP-nand-N16.md) | [Passed](V-nand-N16.md) |
| [Retry a failed read of the boot table](IP-nand-N17.md) | [Passed](V-nand-N17.md) |
| [Choose the newest valid copy after a counter wraps](IP-nand-N18.md) | [Needs evidence](V-nand-N18.md) |

## 설계 기록 · 부팅과 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-BOOT

공장 불량 정보를 반영하고 전원 상실 후 완결된 최신 매핑 표를 선택한다.

11건 · gap 3 · pass 8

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

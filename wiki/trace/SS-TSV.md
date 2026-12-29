# Vertical connections

`SS-TSV` · [Guide](../guide.md) · [Design status](../../index.html)

Keep data aligned with its tags and identify the type and location of a failed connection.

SoC requirement · [SOC-05](SOC-05.md)

| Requirement | Review |
| --- | --- |
| [Preserve bit order through the stack](IP-tsv-T01.md) | [Passed](V-tsv-T01.md) |
| [Keep a stalled command intact](IP-tsv-T02.md) | [Passed](V-tsv-T02.md) |
| [Reset one path without disturbing another](IP-tsv-T03.md) | [Passed](V-tsv-T03.md) |
| [Locate a failed vertical wire](IP-tsv-T04.md) | [Needs evidence](V-tsv-T04.md) |
| [Detect open and stuck wires](IP-tsv-T05.md) | [Needs evidence](V-tsv-T05.md) |
| [Detect shorts between neighboring wires](IP-tsv-T06.md) | [Needs evidence](V-tsv-T06.md) |
| [Catch faults that appear intermittently](IP-tsv-T07.md) | [Needs evidence](V-tsv-T07.md) |
| [Keep diagnostics available after a control fault](IP-tsv-T08.md) | [Needs evidence](V-tsv-T08.md) |
| [Test each core die with a loopback](IP-tsv-T09.md) | [Needs evidence](V-tsv-T09.md) |

## 설계 기록 · 수직 연결과 진단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-TSV

데이터·태그 정렬을 보존하고 고장 종류와 위치를 식별한다.

9건 · gap 6 · pass 3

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

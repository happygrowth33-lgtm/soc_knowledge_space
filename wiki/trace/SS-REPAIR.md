# Lane repair

`SS-REPAIR` · [Guide](../guide.md) · [Design status](../../index.html)

Apply the same repair map at both ends and check it again after a restart.

SoC requirement · [SOC-05](SOC-05.md)

| Requirement | Review |
| --- | --- |
| [Detect and repair failed vertical connections](IP-hbf-tsv.md) | [Deferred](V-hbf-tsv.md) |
| [Match each broken wire to a spare](IP-tsv-T10.md) | [Needs evidence](V-tsv-T10.md) |
| [Evaluate one spare for every 32 signals](IP-tsv-T11.md) | [Needs evidence](V-tsv-T11.md) |
| [Apply the same repair at both ends](IP-tsv-T12.md) | [Needs evidence](V-tsv-T12.md) |
| [Stop safely when a group runs out of spares](IP-tsv-T13.md) | [Needs evidence](V-tsv-T13.md) |
| [Repair independent groups in parallel](IP-tsv-T14.md) | [Needs evidence](V-tsv-T14.md) |
| [Load the repair map before normal traffic](IP-tsv-T15.md) | [Needs evidence](V-tsv-T15.md) |
| [Read the repair map even when a path has failed](IP-tsv-T16.md) | [Needs evidence](V-tsv-T16.md) |
| [Keep a valid repair map through an interrupted update](IP-tsv-T17.md) | [Needs evidence](V-tsv-T17.md) |
| [Meet timing after rerouting a damaged wire](IP-tsv-T18.md) | [Needs evidence](V-tsv-T18.md) |
| [Report which repairs the hardware supports](IP-tsv-T19.md) | [Needs evidence](V-tsv-T19.md) |
| [Run a self-repair request](IP-tsv-T20.md) | [Needs evidence](V-tsv-T20.md) |
| [Report the result of each repair](IP-tsv-T21.md) | [Needs evidence](V-tsv-T21.md) |
| [Keep diagnostic results consistent](IP-tsv-T22.md) | [Needs evidence](V-tsv-T22.md) |

## 설계 기록 · TSV 수리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-REPAIR

양단에 같은 수리 표를 안전하게 적용한다. 복구 불가능한 결함에서 정지하고 결과를 보고한다.

14건 · deferred 1 · gap 13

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

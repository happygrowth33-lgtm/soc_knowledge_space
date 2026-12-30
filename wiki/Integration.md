# 사내 도구와 SoC Knowledge Space 연결

[통합 그림](../architecture/integration_architecture.md)　/　[Mermaid 원본](../diagrams/README.md)　/　[9쪽 보고서](../reports/V10.0/SoC_Knowledge_Space_V10.pdf)

**현재 상태**　V10의 [요구사항과 빌드](../architecture/database_erd.md)는 Git에서 관리하는 자료로 생성한다. 아래 사내 시스템 연결은 시범 운영 제안이다. 연동에 쓰일 비공개 테이블 4개는 배포 DB에 포함되지 않는다.

## 무엇을 어디에서 찾나

| 원본 도구 | 확인할 정보 | 연결 기준 |
|---|---|---|
| Email, Cude | 기술 문의와 결정 후보 | 검토자가 선택한 메시지 ID와 열람 권한 |
| Confluence | 설계 선택 이유와 교훈 | 문서 ID와 해당 버전 |
| Blanket | 요구사항과 승인 기준 | 프로젝트, 요구사항 ID, 개정 번호 |
| Jira | 작업, 담당자, 진행 상태 | 이슈 ID와 관련 ECO |
| Perforce, GitLab | 제출 변경 목록 또는 커밋 | 빌드에 쓴 실제 파일 목록과 해시 |
| Jenkins | 실행별 결과와 실패 원인 | 작업 경로, 빌드 번호, 시험 ID |

요구사항이 개정되면 관련 시험의 적용 범위를 재검토한다. P&R 원본은 [비공개 보관소의 복원 절차](Engineering.md#restore-one-file)를 따른다.

## 재시도 오류가 수정됐는지 확인하는 예

[실제 변경 F-01](../engineering/records/changes.json)은 페이지가 교체된 뒤 재시도 단계가 남는 문제를 다룬다. 두 시험이 통과했지만 태그 교체와 동시 쓰기 확인은 남았다. [연결 예시](../architecture/data_flow.md)에 나오는 `REQ-42`와 `SOC-214`는 설명용 가상 ID이다. Jira 작업 완료, Jenkins 시험 성공, 요구사항 승인, ECO 릴리스 판정을 따로 기록한다.

[시범 운영 기준](../integrations/README.md#pilot-acceptance-tests)은 KV260에서 시험한 4개 요구사항으로 양방향 추적, 중복 방지, 접근 권한과 승인 분리를 확인하는 방법을 제안한다. [에이전트 설계](../architecture/ai_agent_architecture.md)에서 제안한 작업 실행 기능은 사람이 승인하는 범위 안에서만 사용하도록 설계했다.

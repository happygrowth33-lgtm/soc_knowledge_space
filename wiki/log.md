# 변경 이력

## 2026-12-29 · Architecture reviews

- The [architecture index](ARD.md) covers 10 goals and 34 subsystems. Each subsystem records a setup, pass criterion, evidence list and source references for the allocated IP checks.
- [The trace CSV](architecture.csv), dashboard and SQLite export cover 262 IP requirements and 425 paths to physical targets. Counts by goal use distinct IP requirements. The historical layout records and baseline verdicts are unchanged.
- The LLM context now returns architecture decisions, subsystem tests, original citations and layout report links with each query.

## 2026-12-29 · HBF review and English dashboard

- [HBF guide](HBF.md) separates the 50 baseline requirements, 326 checks in the RTL review and 1,139 source entries. Thirteen entries still need a link or a decision to exclude them.
- [The English dashboard](../index.html) keeps the original identifiers and lets readers trace a design goal to registers, checks and physical blocks. The [firmware walkthrough](guide.md) flags the difference between the ST_DEAD definition and the later read test.
- The bandwidth target uses decimal units from HBF Table 2. Page 15 uses TiB/s. No baseline result or hardware qualification changed.

## 2026-12-29 · 첫 번째 설계 검토본

- [원자료](../raw/README.md)에서 HBF, UCIe, AoU, ONFI와 공개 NAND 부품 자료의 판본과 쪽수를 고정했다.
- [ARD 초안](ARD.md)에서 6개 설계 목표와 21개 서브시스템을 제안했다. 이전 검토의 200개 조건과 53개 레이아웃을 연결했다.
- [AoU Appendix D](profile.md)의 위치와 프로파일 ID를 확인했다. Error 메시지 인코딩은 열린 질문으로 남겼다.
- [재시도](retry.md), [플릿 유실](link.md), [FPGA 시험](lab.md)을 고정 검토본과 분리했다. 변경된 하위 회로가 기존 P&R에 미치는 영향도 표시했다.

- [FW 가이드](fw/README.md)와 [상태 DB](../db/README.md)에 채널 레지스터, 컨트롤러 메일박스, IRQ 원인, 응답 공간과 검증 근거를 통합했다.
- [현황판](../index.html)에서 ARD, 레지스터, 응답 코드, IRQ 원인과 물리 블록을 검색해 서로 연결된 검증 결과를 확인할 수 있다.

[홈](../README.md) · [편집 지침](../AGENTS.md)

## 2026-12-29 · 고성능 NAND와 UCIe 3.0

- [ARD-07~10](ARD.md)에서 [신규 요구 62건](trace/proposals.md)을 별도로 배정했다. 배선 이력은 기존 블록에 보존하고 새 시험과 분리했다.
- [장치 5종](trace/profiles.md)의 미정값·평균값·설계 가정을 구분했다. 3 µs와 128개 플레인의 이론 한계가 SG3에 미달하는 이유를 [계산](bandwidth.md)에 남겼다.
- [UCIe 색인](trace/UCIe.md)에서 절 번호별 검토와 설계 조건을 연결했다. 원문과 앞뒤 문맥은 로컬 전용 검색기로 분리했다.
- [현황판](../index.html)과 [DB](../db/README.md)에 신규 조건, 원문 절 위치, FW 링크와 역방향 추적을 추가했다.

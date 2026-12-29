# 판정과 갱신 방법

## 기준선과 관찰 기록

[설계 리비전 c7a3497](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/c7a349799b765724603b5a0f43693a98dc12babf)에서 수집한 소스와 시험 판정을 [검토 리비전 6dd5fda](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping)에 고정했다. [가져오기 도구](../tools/import_design.py)는 Git 객체에서 SQLite와 레이아웃 표를 읽고 소스 336건의 파일 해시를 대조한다. 원문 후보와의 연결 2,415건, 실행 근거 658건은 [검토 데이터](../data/design.json)에 있다. 관련 페이지나 시험 하나가 존재한다는 사실만으로 합격시킬 수 없다.

| 축 | 값 | 해석 |
|---|---|---|
| 구현 | full / partial / model | 구현됨 / 일부 / 모델만 존재 |
| 구현 | absent / unknown / deferred | 없음 / 확인 불가 / 보류 |
| 검증 | pass / pass (모델) | 기준선 지정 조건을 충족 / 모델에서만 충족 |
| 검증 | gap / blocked / deferred | 근거 부족 / 결함 등으로 차단 / 범위 보류 |
| 배치·배선 | clock tree / wires drawn / routed / accepted | 클록 트리 / 스크립트로 선 연결 / 배선 완료 / 해당 블록 판정 기준 통과 |
| 배치·배선 | separate / 재검토 | 별도 증거 필요 / 변경 영향으로 재실행 또는 통합 확인 필요 |

**검증 결과와 P&R의 연결은 관련 블록을 가리킨다.** 블록의 주파수나 판정으로 개별 기능의 통과를 추론하지 않는다. 근거가 없는 기능은 물리 대상의 종류와 결손 사유를 남긴다. 기준선은 개별 설계 조건 200건, 상위 목표 6개, 서브시스템 21개로 읽는다. ARD와 상위 배정은 이번 위키에서 제안했다. 시스템 통합 조건은 판정 범위를 유지하면서 IP 단계에서 추적한다.

## 변경을 반영하는 순서

1. [원문 목록](../raw/README.md)에 판본을 고정하고 본문의 관련 절과 페이지를 확인한다.
2. 관련 개념 노트에 조건, 반례, 확인할 자료와 기존 ID를 연결한다.
3. [배정표](../data/allocation.tsv)에서 각 조건의 주 책임과 물리 범위를 검토한다. 한 조건에 여러 레이아웃이 연결되면 CSV에 여러 줄이 생긴다. 조건 수는 원래 ID로 중복을 제거해 계산한다.
4. 후속 실행은 [관찰 파일](../data/updates.json)과 [시험 기록](lab.md)에 구성·실행 근거·예외와 함께 넣는다. 변경된 매크로와 상위 경로에서 이전 P&R 기록의 적용 가능성을 다시 확인한다.
5. 도구로 다시 생성하고 [변경 이력](log.md)에 남긴다. 새 판정을 채택할 때는 검토 리비전과 소스 리비전을 짝지어 변경하고 기존 결과와 차이를 검토한다.

## 확장 요구사항 판정

[설계 초안](trace/proposals.md)은 ARD-07~10과 신규 서브시스템에 배정한다. 그래프의 `refines`는 신규 IP가 구체화하는 기존 조건이다. 기존 검증 결과를 상속하지 않는다. `trace.csv`와 DB의 `scope`로 baseline과 proposal을 구분한다. 신규 구현은 unassessed이며 `target`은 검토할 코드다.

| 축 | 값 | 의미 |
|---|---|---|
| 검증 | planned / blocked / conditional | 시험 예정 / 선행 자료·결함으로 차단 / 채택 시 검증 |
| 신규 P&R | not_run / unallocated | 대상은 있으나 신규 실행 없음 / 블록 미배정 |
| 신규 P&R | external / not_applicable | 실물·패키지·통합에서 별도 판정 / SW·모델 단독 P&R 비대상 |
| 과거 P&R | historical_stage | 기존 블록의 과거 판정. 신규 실행과 독립이다. |

UCIe의 절 연결은 직접 인용한 절에만 부여한다. 예를 들어 §3.7의 연결이 §3 전체를 심사했다는 뜻은 아니다. 적용 분류는 `ucie_topics.tsv`에서 가장 긴 절 번호 접두어로 정한다. 제외안도 범위 합의와 미지원 기능의 잘못된 광고 방지를 검토한다.

[홈](../README.md) · [요구사항 추적표](trace/index.md) · [P&R](trace/pnr.md)

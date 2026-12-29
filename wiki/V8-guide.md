# V8 · Git 변경과 시험 결과의 유효성

[재검증 목록](V8.md) · [대시보드](../sdd.html#nand/N30) · [SQL 예제](../db/queries.sql)

## 무엇을 판단하나

두 저장소의 커밋된 트리에서 변경 파일, 사양 행과 시험 결과를 읽는다. 비교 시작점은 Knowledge Space의 `2489249`와 Concept to GDS의 `92dd1d8`이다. 검토한 262개 ID를 고정하고 주관·공유 경로를 하나의 요구사항으로 집계한다. 생성된 대시보드 자체와 커밋 전의 로컬 수정은 판정에 반영하지 않는다. 비교 끝점은 각 저장소에서 감시 대상이 바뀐 마지막 커밋이다. 새 영향이 생길 때까지 검사 결과를 그대로 재사용한다.

| 화면 | DB | 처리 |
|---|---|---|
| 재검증 필요 | `required` | RTL·FW·벤치·수용 조건 변경, 시험 삭제·실패·건너뜀, 입력 불일치 또는 다른 형상에서만 확인한 실험을 재검증한다. |
| 범위 검토 | `review` | 제안, 단순 집계, 입력 버전 미상, 연결 미확정 등은 담당자가 적용 범위를 판단한다. |
| 연결 시험 충족 | `covered` | 기존 검증 통과 IP의 연결 시험이 모두 현재 입력으로 통과했다. 새 수용 조건과 승인 여부는 별도로 검토한다. |
| 연결된 변경 없음 | `unchanged` | 현재 매핑에 따른 변경 사유가 없다. 미해결 결함과 검증 공백은 그대로 유지한다. |

정식 검증 판정, HW 구현률, 승인 필드는 갱신 대상에서 제외한다. `v8_status.rerun_required`는 재실행 필요 시 1, 연결 시험 충족 시 0, 나머지는 NULL이다. 소스의 간접 의존성 전체를 알 수 없으므로 새 파일 등 매핑되지 않은 변경은 `v8_unmapped`에서 따로 확인한다. 이름 변경은 삭제와 추가로 비교한다. 기준선에서 연결되지 않은 새 ID는 정식 설계 검토를 거쳐야 한다.

## 추적과 실행

[디렉터리 실험 목록](../data/experiments.json)에 명시된 로그는 각 시험에 연결한 요구사항에서만 집계한다. 예를 들어 `DIR-KV260`은 `nand/N29`, `need/retry`, `NAND-BW-02`에 해당한다. `nand/N30`의 이번 근거는 페이지 이동 시험인 `DIR-MOVE`다. 한 시험을 여러 요구사항에서 인용해도 시험 횟수는 늘어나지 않는다.

수집기는 실행 폴더의 SHA-256 목록과 로그를 대조하고 보드 및 배선 후 결과가 XSim과 같은 상태 값을 반환했는지 검사한다. 기준 설계와 입력 해시가 다른 결과는 `variant`로 기록한다. `pass`는 해당 시험의 통과를 뜻하며 정식 설계 검증 판정은 별도로 관리한다. 배선 성공 여부와 setup, hold, slew 수치는 [물리 설계 보고서](../runs/2026-12-30-directory/README.md#physical-design) 또는 `physical_trial`에서 확인한다.

```sh
make v8 DESIGN=../Anthropic_concept_to_gds
make v8-check DESIGN=../Anthropic_concept_to_gds
python3 tools/context.py nand/N30 --full
python3 tools/context.py gds:rtl/soc/chan_dma.sv --full
```

Python 3.11 이상과 전체 Git 이력이 필요하다. `make`는 다른 저장소 없이 저장된 스냅샷에서 빌드한다. 검토 중에는 `python3 tools/v8.py ../Anthropic_concept_to_gds --design-ref HEAD --knowledge-ref HEAD --output /tmp/v8.json`으로 별도 결과를 만들 수 있다.

- `v8_revision`과 `v8_change`에서 버전과 경로를, `v8_impact`에서 변경 사유를 조회한다. RTL, FW 레지스터 선언·절차, 테스트와 실행 스크립트의 정확한 경로를 이용한다. 두 저장소의 상위 계층은 각각의 할당을 따라간다. 공통 표는 ID별로 비교하며 `ard_details.toml`의 관찰 메모 `open`은 수용 기준에서 제외한다.
- `v8_result`에는 원본 경로, SHA-256, 시험, 결과, 현재 입력과의 관계가 있다. 같은 실행이 여러 IP에 연결되면 여러 행이 생긴다. `v8_pending`은 현재 입력의 통과 근거가 없는 기존 연결 시험 목록이다. 연결 시험이 하나도 없는 조건은 `unmapped_condition`을 확인한다.
- `results/*_tests.json`의 명령과 시험명, 기존 검증 로그의 실행 ID를 대조한다. 횟수만 있는 보고서는 개별 시험 통과로 처리하지 않는다. `data/retests.json`에서 지정한 실험과 읽기 디렉터리 비교 실험은 원본 체크섬, 시험 형상과 적용 범위를 유지한다. 실험 패치를 설계에 적용하지 않는다.

## CI가 새 결과를 기록하는 방법

두 저장소 중 한 곳의 `verification/sdd/` 아래에 JSON 또는 JUnit XML을 커밋한다. `runs/<실행>/sdd-results.json` 또는 `results/<실행>/sdd-results.xml`도 각 저장소의 감시 루트 안에서 읽는다. 연동 대상은 Git에 보존된 결과다. 외부 Jenkins 서버의 비공개 로그는 자동으로 가져오지 않는다.

다음은 형식 예시다. 실제 시험에 사용한 두 커밋 전체 SHA를 넣는다. 실행 결과 한 개로 다른 구성까지 대체하지 않는다.

```json
{"version":1,"design":"<DESIGN_SHA>","knowledge":"<KNOWLEDGE_SHA>","run":"cmd",
 "cases":[{"id":"nand/N07","condition":"all.traffic","test":"traffic","outcome":"pass"}]}
```

```xml
<testsuite>
  <properties>
    <property name="design" value="DESIGN_SHA"/>
    <property name="knowledge" value="KNOWLEDGE_SHA"/>
    <property name="run" value="cmd"/>
  </properties>
  <testcase id="nand/N07" condition="all.traffic" name="traffic"><failure/></testcase>
</testsuite>
```

`pass`, `fail`, `skip`, `error`를 받는다. JUnit의 `failure`, `error`, `skipped`를 구분한다. 실행별 고정 파일을 사용해 해당 실행의 현재 결과를 교체하고 이력은 Git에 남긴다. 동시에 남은 실패·이전 형상·미확인 시험은 통과로 덮을 수 없다. 실행 ID, 조건 ID와 시험명은 `sdd_evidence`를 기준으로 대조한다. 버전이 누락되거나 기준선 이후 이력에 없으면 입력 일치로 인정하지 않는다. 두 커밋 사이의 관련 파일과 매핑이 없는 입력 변경도 보수적으로 처리한다. 파일 형식이 깨지면 기존 스냅샷을 유지하고 수집을 중단한다.

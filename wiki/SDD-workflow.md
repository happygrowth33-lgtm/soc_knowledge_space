# SDD 운영과 판정 기준

[한국어 통합 화면](../sdd.html) · [현황](SDD.md) · [대시보드](../index.html#sdd/sys/S31) · [DB 조회](../db/queries.sql)

두 저장소를 같은 폴더에 받았다면 한국어 통합 화면의 연결 모드(`sdd.html?paired=1#sys/S31`)에서 Knowledge Space와 Concept to GDS를 차례로 연다. 단독 파일은 [sdd.html](../sdd.html)을 다운로드해 브라우저로 열면 된다. 필터는 아래 목록에 적용된다. 상단 수치는 선택한 영역의 전체 현황이다.

개발자는 기존 환경에서 구현과 시험을 계속한다. 요구사항 담당자는 공통 IP ID를 기준으로 사양, 조건, 코드, 실행 결과와 남은 조치를 검토한다. 이번 연결은 고정된 두 검토본을 대조하는 방식이다. 자동 승인과 외부 업무 생성은 연결하지 않았다.

## 어디서 무엇을 검토하나

| 담당 | 시작점 | 확인할 내용 |
|---|---|---|
| 아키텍트 | [ARD와 서브시스템](ARD.md) | 입력 문서와 적용 조건, 주관 IP와 공유 경로, 확정이 필요한 결정 |
| RTL | [설계 경로](sdd.csv) | 구현 파일과 줄, 조건별 판정, 영향을 받는 시험과 물리 블록 |
| FW | [채널 레지스터](fw/registers.md), `gds:DMA_DONE` | 주소, 읽기 부작용, 호출 순서, 복구 조건과 담당 IP |
| 검증 | [두 검토본의 차이](SDD.md#hbf-review-differences) | 빌드와 자극, 실행 근거, 결함과 재시험 조건 |
| 승인 책임자 | [SQL](../db/queries.sql) | 적용 범위, 필수 조건, 근거와 승인 기록. 비어 있는 승인 칸은 미승인으로 유지 |

두 저장소 모두 ARD → SoC Spec (Requirement) → Subsystem → IP 네 단계로 읽는다. Knowledge Space는 조직의 검토 항목을, Concept to GDS는 설계의 기능 배정을 보여준다. 상위 ID가 같아도 의미가 다를 수 있다. 두 경로는 검토한 IP ID에서 연결한다. 하나의 IP에 공유 경로가 여러 개여도 구현률과 검증 충족률은 한 번만 센다.

## sys/S31

[DMA 전송 도중 링크 단절](sdd/SYS.md#ip-sys-s31)은 계획된 리셋보다 강한 프로젝트 요구사항이다. HBF 0.7.0 [82쪽](../raw/hbf.pdf#page=82)의 `HBF07.p082.b01.s01`, `HBF07.p082.b01.s02`와 [SoC 설계 265행](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md#L265)을 함께 검토한다. 계획된 리셋 전에 요청을 비우라는 조건만으로 전송 중 장애 복구가 입증되지는 않는다.

1. Knowledge Space의 `ARD-06 → SOC-06 → SS-QUAL`에서 시스템 시험 범위를 확인한다.
2. 설계의 `ARD-CONTROL → SOC-RECOVER → SS-FAULT`에서 주관 동작을, `SOC-EXEC → SS-HOST`에서 공유 책임을 확인한다.
3. [전송 RTL](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)과 [레지스터](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/dma_regs.sv#L143)를 확인한다. FW는 `DMA_DONE`을 한 번만 읽어 저장한다. 오류는 `DMA_ERR_PAGE`의 유효 비트와 페이지를 먼저 저장한 뒤 `DMA_ERR_CODE`를 읽는다. 코드를 읽으면 큐에서 오류가 빠진다.
4. `W15`에서 `sys/S31/required`를 조회한다. 현재 구현은 `partial`, 검증은 `gap`이다. 이 조건에 연결된 실행 근거가 없으므로 기존 복구 실험으로 통과 처리하지 않는다.

**다음 시험 제안** 주소·데이터·응답 단계에서 단일 링크 또는 두 링크를 끊고 복구 리셋 길이를 바꾼다. 독립 비교기가 수락된 각 요청에 대해 정상 완료 또는 명시적 오류를 정확히 한 번 관찰해야 한다. 정상 완료 데이터는 원본과 바이트 단위로 같아야 하며 부분 페이지를 성공으로 공개하면 실패다. 복구 시간과 영향받지 않은 채널의 진행 한계는 기준 클록과 함께 확정해야 한다. 아직 실행 결과나 승인 조건으로 집계하지 않는다.

## 조회와 재현

```sh
python3 tools/context.py sys/S31 --full
python3 tools/context.py gds:DMA_DONE --full
python3 tools/context.py gds:SS-FAULT --full
python3 tools/context.py gds:W15 --full
python3 tools/context.py gds:finding/own.2 --full
python3 tools/context.py HBF07.p082.b01.s01 --full
```

`gds:`를 붙이면 설계 식별자에서 역추적한다. 기본 검색은 기존 위키 식별자를 먼저 해석한다. `sdd.paths`에 설계 경로, `sdd.acceptance`에 조건, `sdd.guides`에 FW 순서, `sdd.files`에 고정 커밋의 코드와 근거 링크가 있다. `physical_design`에는 과거 배치·배선 실행 범위가 표시된다. 개별 블록의 배선 성공과 패키지 승인을 구별한다.

## 버전 갱신

- [기존 판정 기준](method.md)의 검토본은 유지한다. `data/sdd.json`은 설계 검토본의 공개 프로젝트 메타데이터만 저장한다. 설계 원본은 Git 객체에서 읽는다. `make`는 다른 저장소나 비공개 원문 없이 재생성된다.
- 두 저장소를 나란히 체크아웃하면 `python3 tools/sdd.py check ../Anthropic_concept_to_gds`로 저장된 버전과 현재 설계 입력의 변경을 검사한다. 로컬 작업 중인 파일은 비교하지 않는다. 두 대시보드 사이를 오가려면 `index.html?paired=1#sdd/sys/S31`을 연다. 독립 배포본에서는 위키와 GitHub 근거 링크를 사용한다.
- 새 검토본을 채택하기 전에 원본과 실험 기록을 검토한다. 기존과 다른 사양이나 설계 판정은 [갱신 순서](method.md)에 따라 별도로 검토한다. 승인한 버전의 전체 커밋 ID로 `python3 tools/sdd.py sync ../Anthropic_concept_to_gds --revision "$SHA"`를 실행하고 `make`와 `check`를 다시 실행한다. 설계 기준, 소스 위치, 검증 기록, 배치 표가 달라지면 자동 갱신이 중단된다.
- HBF 실험 기록은 `data/lab.json`과 `data/hbf_checks.json`, 설계 그래프는 별도의 고정 커밋에 있다. 두 판본 사이의 차이는 재검토 대상이다. 원문 ID, 문장과 줄 번호를 비교하고 실험 형상과 결과 유효성을 확인한 뒤 두 실험 파일을 함께 갱신한다.

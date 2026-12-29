# Qualify the physical UCIe link

`SOC-10` · [Guide](../guide.md) · [Design status](../../index.html)

Test the x64 link at 32 GT/s with an independent partner. Make capabilities, faults and recovery history available to firmware.

Architecture goal · [ARD-10](ARD-10.md)

| Subsystem | What it must do |
| --- | --- |
| [Link training](SS-TRAIN.md) | Test successful startup, refusal, timeouts and lane repair through retraining. |
| [Signal integrity](SS-SI.md) | Measure clock, power, receive margin and bit errors at the same speed on the same package. |
| [Link management](SS-LINKFW.md) | Identify standard and local registers. Test discovery, setup and recovery through firmware. |
| [Compliance testing](SS-COMPLY.md) | Record the independent partner, test equipment, protocols and options covered by each result. |

## 설계 기록 · UCIe 물리 링크와 운영·준수 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → SOC-10

UCIe-A x64 32 GT/s의 트레이닝·배선·전기 적합성을 검증한다. FW가 지원 기능, 오류, 복구 이력을 읽을 수 있게 하고 관리·시험 기능의 적용 조건을 기록한다.

HBF 스택의 수직 적층과 호스트 UCIe-3D는 별도 선택이다. PHY 계측, 패키지 추출, 독립 적합성 결과와 FW 회귀시험을 각각 제출한다.

## 하위 검증 계획

19건 · 시험 예정 7 · 조건부 4 · 차단 8

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [논리 PHY와 훈련](SS-TRAIN.md) | 초기 기동부터 레인 복구·재훈련까지 정상·거부·시간 초과 경로를 검증한다. | 5 |
| [전기 계층과 패키지](SS-SI.md) | x64 범프·클록·전원·채널·수신 여유와 BER을 동일한 속도와 패키지 조건에서 확인한다. | 5 |
| [링크 FW와 관리 기능](SS-LINKFW.md) | 표준 레지스터와 로컬 주소 공간을 구분하고 발견·초기화·오류 처리·선택 관리 기능을 시험한다. | 6 |
| [적합성·독립 상대·제외 범위](SS-COMPLY.md) | 시험 장치와 독립 상대, 외부 프로토콜 및 미채택 옵션에 대해 판정 범위를 기록한다. | 3 |

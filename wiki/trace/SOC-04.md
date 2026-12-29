# Keep the NPU supplied with data

`SOC-04` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the same hardware and firmware can run the target models and keep up with their memory traffic.

Architecture goal · [ARD-04](ARD-04.md)

| Subsystem | What it must do |
| --- | --- |
| [Expert and attention engines](SS-EXEC.md) | Check model dimensions and deliver the right weights, activations, keys and values to each engine. |
| [Memory traffic](SS-NOC.md) | Check throughput, tail latency and timing when traffic flows in both directions. |
| [NPU firmware](SS-FW.md) | Issue each layer on time, log data errors and compare the results of repeated runs. |

## 설계 기록 · NPU 실행과 메모리 시스템

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → SOC-04

모델별 형상·메모리 사용률·지연 조건과 온칩 네트워크 처리량을 충족하고, 재실행 시 데이터와 제어 순서를 보존한다.

대체 블록이나 체인 모델로 얻은 결과의 적용 범위를 명시한다. 전체 칩 부하와 펌웨어를 결합한 시험을 분리한다.

## 하위 검증 기준선

23건 · blocked 1 · gap 21 · pass (모델) 1

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [전문가·어텐션 실행](SS-EXEC.md) | 모델별 형상과 선택 수를 검사하고 가중치·활성값·키와 값을 연산기에 공급한다. | 6 |
| [메모리·인터커넥트](SS-NOC.md) | 동시 접근과 양방향 전송에서 처리량, 꼬리 지연과 타이밍 여유를 확인한다. | 9 |
| [실행 제어·펌웨어](SS-FW.md) | 레이어를 기한 안에 발행하고 데이터 오류를 기록한다. 재실행 결과의 일관성을 확인한다. | 8 |

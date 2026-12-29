# Keep the NPU supplied with data

`ARD-04` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the same hardware and firmware can run the target models and keep up with their memory traffic.

SoC requirement · [SOC-04](SOC-04.md)

## 설계 기록 · NPU 실행과 메모리 시스템

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

동일한 하드웨어와 펌웨어로 여러 모델의 전문가 연산과 어텐션을 실행한다.

## 근거

docs/design/soc.md §2의 R1~R23

## 배정된 SoC 요구사항

[SOC-04](SOC-04.md) · 모델별 형상·메모리 사용률·지연 조건과 온칩 네트워크 처리량을 충족하고, 재실행 시 데이터와 제어 순서를 보존한다.

## 검토 조건

대체 블록이나 체인 모델로 얻은 결과의 적용 범위를 명시한다. 전체 칩 부하와 펌웨어를 결합한 시험을 분리한다.

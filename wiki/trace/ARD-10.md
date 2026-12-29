# Qualify the physical UCIe link

`ARD-10` · [Guide](../guide.md) · [Design status](../../index.html)

Test the x64 link at 32 GT/s with an independent partner. Make capabilities, faults and recovery history available to firmware.

SoC requirement · [SOC-10](SOC-10.md)

## 설계 기록 · UCIe 물리 링크와 운영·준수 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

패키지 실물에서 채널을 기동·관측·격리할 수 있고, 지원을 광고한 기능만 독립 상대와 재현할 수 있어야 한다.

## 근거

ARD-02·05·06의 상세화. UCIe 3.0 §§4~11과 부록 A·B, HBF §§5, 7.

## 배정된 SoC 요구사항

[SOC-10](SOC-10.md) · UCIe-A x64 32 GT/s의 트레이닝·배선·전기 적합성을 검증한다. FW가 지원 기능, 오류, 복구 이력을 읽을 수 있게 하고 관리·시험 기능의 적용 조건을 기록한다.

## 검토 조건

HBF 스택의 수직 적층과 호스트 UCIe-3D는 별도 선택이다. PHY 계측, 패키지 추출, 독립 적합성 결과와 FW 회귀시험을 각각 제출한다.

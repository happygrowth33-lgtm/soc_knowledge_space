# Build and repair the die stack

`ARD-05` · [Guide](../guide.md) · [Design status](../../index.html)

Find faulty vertical connections, apply repairs at both ends and confirm that the repair survives a restart. Verify the package under load.

SoC requirement · [SOC-05](SOC-05.md)

## 설계 기록 · 적층, TSV와 물리 통합

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

코어 다이와 베이스 다이 사이의 신호를 보존하고 적층 이후의 결함을 검출·격리한다.

## 근거

HBF 물리 인터페이스, TSV 검토표와 패키지 설계

## 배정된 SoC 요구사항

[SOC-05](SOC-05.md) · 수직 연결 순서, 불량선 진단, 수리 표의 원자성과 재기동을 검증한다. 제조·조립 조건에서 지연, 전류, 열과 수율의 근거를 확보한다.

## 검토 조건

32+1 예비선은 프로젝트 제안이다. 단일 블록 배치·배선과 완성 다이 또는 패키지 검증을 구분한다.

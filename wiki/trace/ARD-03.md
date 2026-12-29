# Keep NAND data intact during recovery

`ARD-03` · [Guide](../guide.md) · [Design status](../../index.html)

Return the correct version of each page across retries, block replacement and restarts. Tell the host when recovery fails.

SoC requirement · [SOC-03](SOC-03.md)

## 설계 기록 · NAND 데이터 무결성과 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

불량 셀, 매핑 변경, 재시작 중에도 같은 논리 페이지의 정상 데이터를 잃거나 잘못 반환하지 않는다.

## 근거

HBF 명령·상태 정의, 저장장치 검토표와 설계의 코어 모델

## 배정된 SoC 요구사항

[SOC-03](SOC-03.md) · 코어 명령을 직렬화하고 매핑 세대, 오류 정정, 읽기 재시도, 블록 교체, 부팅 표와 수명 경보를 일관되게 관리한다.

## 검토 조건

디지털 회귀시험과 공급사별 NAND 분포·보존·수명 증거를 개별 판정한다. ONFI 예제의 수치를 HBF 제품에 대입하지 않는다.

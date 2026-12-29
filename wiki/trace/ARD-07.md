# Compare NAND devices on equal terms

`ARD-07` · [Guide](../guide.md) · [Design status](../../index.html)

Keep a separate profile for each device. Enable only the commands, timings and geometry that its data supports.

SoC requirement · [SOC-07](SOC-07.md)

## 설계 기록 · 교체 가능한 NAND 모델과 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

저장 매체 후보의 성능·용량과 인터페이스를 같은 기준으로 비교하고, 검증용 장치와 제품 후보가 뒤섞이지 않게 한다.

## 근거

S34ML04G3와 ONFI 문서, SK hynix 321단·375단, KIOXIA XL-FLASH 공개 자료. 후보 5종은 프로젝트 선택이다.

## 배정된 SoC 요구사항

[SOC-07](SOC-07.md) · 5개 프로파일별 출처, 검증 범위와 미정 파라미터를 보존한다. ONFI 장치와 내부 코어 버스를 분리하고 검증된 형상·타이밍·명령 조합만 허용한다.

## 검토 조건

프로파일 교체 전후 탐색·거부 시험, 단위·출처 검사, FW 호환성 표가 필요하다. 발표 수치만으로 실제 다이의 보장값을 채우지 않는다.

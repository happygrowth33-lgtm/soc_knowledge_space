# Keep NAND data intact during recovery

`SOC-03` · [Guide](../guide.md) · [Design status](../../index.html)

Return the correct version of each page across retries, block replacement and restarts. Tell the host when recovery fails.

Architecture goal · [ARD-03](ARD-03.md)

| Subsystem | What it must do |
| --- | --- |
| [NAND scheduling](SS-CMD.md) | Preserve command order and let other planes keep working when one stalls. |
| [Boot and recovery](SS-BOOT.md) | Apply the factory defect map and load the latest complete mapping table after a power loss. |
| [NAND device model](SS-MEDIA.md) | Match the chosen device’s layout, timing, pins and command rules. Record the assumptions behind the model. |
| [Error correction and retry](SS-ECC.md) | Keep the same page version when changing the read voltage. Report warnings and failures accurately. |
| [Block management](SS-FTL.md) | Replace bad blocks, track wear and refresh pages before the data becomes unreliable. |

## 설계 기록 · NAND 데이터 무결성과 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → SOC-03

코어 명령을 직렬화하고 매핑 세대, 오류 정정, 읽기 재시도, 블록 교체, 부팅 표와 수명 경보를 일관되게 관리한다.

디지털 회귀시험과 공급사별 NAND 분포·보존·수명 증거를 개별 판정한다. ONFI 예제의 수치를 HBF 제품에 대입하지 않는다.

## 하위 검증 기준선

55건 · blocked 2 · gap 26 · pass 27

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [NAND 명령 스케줄러](SS-CMD.md) | 명령의 소유권과 순서를 지키고 정체, 리셋, 무응답에서도 다른 플레인의 진행을 보장한다. | 10 |
| [부팅과 복구](SS-BOOT.md) | 공장 불량 정보를 반영하고 전원 상실 후 완결된 최신 매핑 표를 선택한다. | 11 |
| [NAND 코어 모델과 장치](SS-MEDIA.md) | 기하 구조, 핀, 타이밍과 명령 제약을 구현하고 실제 셀 물성과 모델 가정을 분리한다. | 9 |
| [오류 정정과 읽기 재시도](SS-ECC.md) | 읽기 전압을 바꿔도 같은 페이지 세대를 유지하고 실패와 경고를 정확하게 전달한다. | 8 |
| [블록 관리와 수명](SS-FTL.md) | 불량 블록을 교체하고 마모, 읽기 교란, 데이터 보존과 수명 경보를 관리한다. | 17 |

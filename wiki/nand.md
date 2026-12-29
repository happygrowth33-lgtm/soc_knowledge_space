# 공개 NAND를 어디까지 사용할 수 있나

[ARD-07 장치 교체](trace/ARD-07.md) · [ARD-08 공급과 신뢰성](trace/ARD-08.md) · [5개 후보별 요구사항과 출처](trace/profiles.md)

고성능 목표에는 세 종류의 근거가 필요하다. 고집적 후보는 [321단 TLC](trace/IP-NAND-REF-02.md)와 [375단 V10](trace/IP-NAND-REF-03.md)의 공개 자료로 비교한다. [XL-FLASH Gen3](trace/IP-NAND-REF-04.md)의 평균 3 µs는 지연 민감도를 살펴보는 데 쓴다. 실제 HBF 핀과 독립 플레인 수는 [내부 코어 계약](trace/IP-NAND-REF-05.md)에서 검증해야 한다. 이들 특성을 합친 상용 부품은 확인하지 않았다.

## FW가 프로파일을 바꿀 때

1. [ONFI 탐색](trace/IP-NAND-ONFI-01.md)과 내부 코어 형상 경로를 구분한다. NAND-REF ID는 DB에서 비교할 때 사용하는 키다. VID나 JEDEC 장치 ID로 쓰지 않는다.
2. [고속 모드](trace/IP-NAND-ONFI-02.md)를 선택할 때는 인터페이스 계열, 버스 폭, 모드 지원, 타이밍과 기동 절차를 독립 확인한다. [ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf)의 4,800 MT/s와 Toggle DDR의 발표 수치가 같아도 호환성을 가정하지 않는다.
3. [저장 형식](trace/IP-NAND-ECC-01.md)과 [세대별 재시도](trace/IP-NAND-ECC-03.md)를 검증한 뒤 [FTL](trace/IP-NAND-LIFE-02.md) 및 [열·수명](trace/SS-LIFE.md) 회귀시험으로 진행한다. 미확정 파라미터는 실제 쓰기·소거 조건으로 채택하지 않는다.

## 기능 기준 장치

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [코어 모델](trace/SS-MEDIA.md) → [기하 구조](trace/IP-nand-N19.md)

**공개 비교 대상으로 SkyHigh Memory S34ML04G3를 택했다.** 공개된 파라미터 페이지와 타이밍 표가 있어 장치 탐색과 페이지 형상 검사에 쓸 수 있다. HBF의 고속 코어 인터페이스는 별도 모델로 유지한다. SK hynix 제품으로 바꾸려면 부품 번호와 실제 코어 전송 규약, 오류 정정 요구량, 전압별 재시도와 온도·보존 자료가 필요하다.

| 확인할 값 | 공개 부품 기준 | 프로젝트에서 확인할 차이 |
|---|---|---|
| 인터페이스 | x8 SLC, ONFI 1.0 | 내부 코어 버스에는 명령·상태·데이터 변환 계층이 필요하다. |
| 페이지 | 데이터 4,096 B와 여유 공간 256 B | 데이터 크기가 같아도 ECC 배치가 다르다. |
| 블록·LUN | 블록당 64페이지, 2,048블록, 1 LUN | 데이터 영역은 512 MiB다. 호스트가 보는 HBF 스택 용량과 구분한다. |
| 단일 플레인 감지 | 대표 55 µs, 최대 350 µs | 대표 시간만으로 계산한 배열 상한은 74.47 MB/s다. |

근거는 [S34ML04G3](../raw/README.md) PDF p.1, p.17~20 표 14, p.34 AC 특성이다. [ONFI 2.2](../raw/README.md) p.107~124는 인터페이스 참조용이다. ONFI 2.2의 모든 명령을 이 부품에 요구하지 않는다.

## 256 B가 모자라는 이유

[설계의 BCH 인코더](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf_ecc/bch_enc.sv)는 데이터 512비트를 저장용 576비트로 바꾼다. 4 KiB에서 64개 코드워드, 데이터 외 512 B가 필요하다. 이 형식을 그대로 쓰면 여유 영역이 256 B 부족하다. 실제 장착 전에 외부 메타데이터 저장 위치 또는 별도 부호화 방식을 정해야 한다.

## 파라미터 페이지를 읽는 순서

ONFI 서명과 지원 리비전을 확인하고 256 B 사본마다 바이트 0~253의 CRC를 대조한다. 초기값은 `0x4F4E`, 다항식은 `0x8005`이며 바이트당 상위 비트부터 처리한다. 저장 CRC는 254~255에 작은 바이트부터 들어간다. 검증된 사본에서 80~85, 92~100을 읽어 위 표와 대조한다. 이 CRC와 [UCIe의 CRC](link.md)는 비트 입력 순서와 초기값이 다르다.

[정정 경계](trace/V-nand-N28.md) · [보존 수명](trace/V-nand-N40.md) · [SG3 연산](bandwidth.md) · [홈](../README.md)

# NAND 매체 선택과 근거

[홈](../../README.md) · [ARD](../ARD.md) · [추적표](index.md) · [신규 조건](proposals.md)

[ECC·형상 계산](../nand.md) · [공급량 계산](../bandwidth.md)

셀 종류와 다이 용량은 공개된 값만 사용한다. 대시 표시는 미확정이다. HBF 논리 페이지와 물리 페이지를 구별한다.

| ID | 후보 | 근거 | 셀 | 다이 용량 | 물리 데이터+여유 B | 읽기 µs | 수치 해석 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | SkyHigh S34ML04G3 | datasheet | SLC | 4 Gb | 4096+256 | 55 | 단일 플레인 tR 대표값. 최대 350 µs |
| [NAND-REF-02](IP-NAND-REF-02.md) | SK hynix 321단 | production | TLC | 1 Tb | — | — | 미공개 |
| [NAND-REF-03](IP-NAND-REF-03.md) | SK hynix V10 375단 | development | — | — | — | — | 미공개 |
| [NAND-REF-04](IP-NAND-REF-04.md) | KIOXIA XL-FLASH Gen3 | prototype | — | — | — | 3 | 평균 읽기 지연. tR 보장값 미확인 |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF Custom Core Die | design | — | — | — | 2 | 플레인당 tR 설계 가정 |

## [NAND-REF-01](IP-NAND-REF-01.md) · 기능 및 탐색 시험

현 ECC 형식으로 여유 영역 256 B 부족

[SLC p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [SLC p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [SLC p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R)

연결 조건 · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-ONFI-01](IP-NAND-ONFI-01.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md) · [NAND-ONFI-04](IP-NAND-ONFI-04.md) · [NAND-ECC-01](IP-NAND-ECC-01.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)

## [NAND-REF-02](IP-NAND-REF-02.md) · 양산 1 Tb TLC 비교

부품별 페이지·LUN·전압·시퀀스·tR 분포

[SK hynix 321단 1 Tb TLC 양산 발표](https://news.skhynix.co.kr/mass-production-of-321-layer-nand/) · [SK hynix 321단 QLC cSSD 공급 발표](https://news.skhynix.co.kr/begin-supply-321-layer-qlc-nand-cssd/)

연결 조건 · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-ONFI-01](IP-NAND-ONFI-01.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md) · [NAND-ONFI-04](IP-NAND-ONFI-04.md) · [NAND-BW-02](IP-NAND-BW-02.md) · [NAND-ECC-02](IP-NAND-ECC-02.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)

## [NAND-REF-03](IP-NAND-REF-03.md) · 집적도·전력 효율 비교

절대 에너지와 동일 부하 기준선, HBF 채택 여부

[SK hynix FMS 2026 HBF 및 V10 개발 발표](https://news.skhynix.com/en/hbf-at-fms-2026/)

연결 조건 · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-ONFI-01](IP-NAND-ONFI-01.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md) · [NAND-ONFI-04](IP-NAND-ONFI-04.md) · [NAND-BW-02](IP-NAND-BW-02.md) · [NAND-ECC-02](IP-NAND-ECC-02.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-03](IP-NAND-LIFE-03.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)

## [NAND-REF-04](IP-NAND-REF-04.md) · 저지연 민감도 분석

분위수·부하 조건·페이지 형상·동시성

[KIOXIA XL-FLASH 제품군 공개 특성](https://www.kioxia.com/en-jp/business/memory/xlflash.html) · [KIOXIA XL-FLASH Gen3 프로토타입 평균 지연](https://www.kioxia.com/en-jp/business/news/2026/20261125-1.html)

연결 조건 · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-ONFI-01](IP-NAND-ONFI-01.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md) · [NAND-ONFI-04](IP-NAND-ONFI-04.md) · [NAND-BW-01](IP-NAND-BW-01.md) · [NAND-BW-02](IP-NAND-BW-02.md) · [NAND-ECC-02](IP-NAND-ECC-02.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-03](IP-NAND-LIFE-03.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)

## [NAND-REF-05](IP-NAND-REF-05.md) · 4 KiB 논리 페이지, 채널당 128개 독립 플레인 가정

공급사 계약과 물리 페이지·ECC·실측값

[HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

연결 조건 · [NAND-REF-05](IP-NAND-REF-05.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md) · [NAND-ONFI-04](IP-NAND-ONFI-04.md) · [NAND-BW-01](IP-NAND-BW-01.md) · [NAND-BW-02](IP-NAND-BW-02.md) · [NAND-BW-03](IP-NAND-BW-03.md) · [NAND-BW-04](IP-NAND-BW-04.md) · [NAND-ECC-01](IP-NAND-ECC-01.md) · [NAND-ECC-02](IP-NAND-ECC-02.md) · [NAND-ECC-03](IP-NAND-ECC-03.md) · [NAND-ECC-04](IP-NAND-ECC-04.md) · [NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-02](IP-NAND-LIFE-02.md) · [NAND-LIFE-03](IP-NAND-LIFE-03.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)

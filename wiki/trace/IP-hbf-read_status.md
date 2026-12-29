# Tell the host when read data is safe to use

`IP-hbf-read_status` · [Guide](../guide.md) · [Design status](../../index.html)

Distinguish a corrected read from lost data, a blocked request or an invalid address. Moving a page during a retry must never turn a good read into a loss report.

**Review note** · A read could report data loss during a page move. Repeat the test with a host rewrite between attempts.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/read_status)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → IP-hbf-read_status → [V-hbf-read_status](V-hbf-read_status.md)

Physical design · [hbf_rd_port](PNR-hbf_rd_port.md) · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## 설계 기록 · 읽기 상태 코드와 오류 보고

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → `need/read_status` → [검증 blocked](V-hbf-read_status.md)

## 판정할 조건

주소·필드·열 제한·정정·유실 상태를 각각 주입하여 데이터 유무와 상태 코드를 대조한다. 재시도 중 블록 이동에서 허위 유실이 없어야 한다.

## 출처

ontology/hbf_requirements.toml:84

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19, 42, 57, 59, 60, 118, 119, 120, 121

## 구현 기준선

`full` · 요청 오류와 블록 상태, 열 제한을 응답으로 전달하는 경로가 있다. 재시도 중 페이지 이동 결함은 검증을 차단한다.

- [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72)
- [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)
- [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)

## 추적

[시험·증거·보류 사유](V-hbf-read_status.md) → [hbf_rd_port · accepted](PNR-hbf_rd_port.md) / [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## 관련 신규 조건

[NAND-ECC-04](IP-NAND-ECC-04.md)

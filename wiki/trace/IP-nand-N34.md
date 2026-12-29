# Limit the impact of a failed program operation

`IP-nand-N34` · [Guide](../guide.md) · [Design status](../../index.html)

Identify every page affected by a failed program. Check that unrelated data stays readable.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N34)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N34 → [V-nand-N34](V-nand-N34.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_dat](PNR-hbf_dat.md)

## 설계 기록 · 프로그램 실패의 오류 범위

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N34` → [검증 pass](V-nand-N34.md)

## 판정할 조건

실패 페이지의 명령은 0x7, 대기 후속 페이지는 0x6 정보 2다. 이전 페이지와 다른 블록의 데이터가 보존돼야 한다.

## 출처

HBF07.p019.b10.s01 · docs/design/hbf_die.md:50

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 쓰기 재실행의 해당 문장만 연결했다.

- [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384)
- [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)

## 추적

[시험·증거·보류 사유](V-nand-N34.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

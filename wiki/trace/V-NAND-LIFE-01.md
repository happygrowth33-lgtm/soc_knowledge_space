# Refresh data before wear affects reads

`V-NAND-LIFE-01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure errors over temperature, erase cycles, age and repeated reads. Set a refresh point with margin for the worst supported conditions.

**Review note** · Define the sample size, cell distributions and acceptable failure rate for each device.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [IP-NAND-LIFE-01](IP-NAND-LIFE-01.md) → V-NAND-LIFE-01

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md) · [media](PNR-media.md)

## 설계 기록 · 수명과 교란에 따른 판독 한계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [NAND-LIFE-01](IP-NAND-LIFE-01.md) → V-NAND-LIFE-01

**신규 검증 · 차단**

매체별 분포, 표본 수와 허용 한계가 미확정이다.

## 시험과 합격 기준

새 블록과 마모 말기 블록에 고온 보존·반복 판독·인접 프로그램 부하를 가한다. 경보 선행과 데이터 무결성을 확인한다.

## 기존 시험을 조사할 출발점

[nand/N32](V-nand-N32.md) · [nand/N38](V-nand-N38.md) · [nand/N39](V-nand-N39.md) · [nand/N40](V-nand-N40.md) · [nand/N43](V-nand-N43.md) · [nand/N44](V-nand-N44.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)

# Measure the power cost of a 375-layer die

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`V-NAND-REF-03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Use the SK hynix V10 announcement as a comparison point. Confirm energy per useful byte on matched workloads before assigning a power budget.

**Original review note** · The comparison sample and measurement conditions are still unknown.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-03)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [IP-NAND-REF-03](IP-NAND-REF-03.md) → V-NAND-REF-03

## Source and evidence

[SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/)

Integration test · [NAND selection](SS-PROFILE.md)

### Physical targets

[media](PNR-media.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · V10 375단 전력 효율 비교

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [NAND-REF-03](IP-NAND-REF-03.md) → V-NAND-REF-03

**신규 검증 · 차단**

비교 표본과 측정 조건이 미공개다.

## 시험과 합격 기준

같은 전압·온도·읽기 패턴과 측정 경계에서 두 세대의 유효 바이트/J를 측정하고 차이와 오차를 보고한다.

## 기존 시험을 조사할 출발점

[need/heat](V-hbf-heat.md) · [nand/N32](V-nand-N32.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[media · external](PNR-media.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

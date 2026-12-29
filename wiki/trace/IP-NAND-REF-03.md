# Measure the power cost of a 375-layer die

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`IP-NAND-REF-03` · [Guide](../guide.md) · [Design status](../../index.html)

Use the SK hynix V10 announcement as a comparison point. Confirm energy per useful byte on matched workloads before assigning a power budget.

**Original review note** · The comparison sample and measurement conditions are still unknown.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-03)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → IP-NAND-REF-03 → [V-NAND-REF-03](V-NAND-REF-03.md)

Physical design · [media](PNR-media.md) · [package](PNR-package.md)

## Source and acceptance

[SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/)

Review the [subsystem test](SS-PROFILE.md) and [Blocked](V-NAND-REF-03.md) for this requirement.

## 설계 기록 · V10 375단 전력 효율 비교

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → NAND-REF-03 → [차단](V-NAND-REF-03.md)

**신규 설계 조건 · 검토 초안**

발표된 전 세대 대비 성능/W 2.5배는 개발 지표로만 기록한다. HBF 채택, 절대 pJ/bit와 tR은 독립 근거를 요구한다.

## 근거와 적용 판본

[SK hynix FMS 2026 HBF 및 V10 개발 발표](https://news.skhynix.com/en/hbf-at-fms-2026/)

## 기존 설계와의 관계

[need/heat](IP-hbf-heat.md) · [nand/N32](IP-nand-N32.md)

검토할 코드 · [rtl/hbf/hbf_therm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_therm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · NAND-REF-03

FW 관측점 · [TEMP](../fw/registers.md#temp)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-REF-03.md) → [media · external](PNR-media.md) / [package · external](PNR-package.md)

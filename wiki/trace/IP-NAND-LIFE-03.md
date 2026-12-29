# Measure bandwidth after the stack warms up

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`IP-NAND-LIFE-03` · [Guide](../guide.md) · [Design status](../../index.html)

Run error correction, refresh and retries together. Record temperature, power and useful throughput before and after the temperature settles.

**Original review note** · We need package thermal resistance, cooling conditions and a minimum sustained transfer rate.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → IP-NAND-LIFE-03 → [V-NAND-LIFE-03](V-NAND-LIFE-03.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [package](PNR-package.md)

## Source and acceptance

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/)

Review the [subsystem test](SS-LIFE.md) and [Blocked](V-NAND-LIFE-03.md) for this requirement.

## 설계 기록 · 열 평형과 지속 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → NAND-LIFE-03 → [차단](V-NAND-LIFE-03.md)

**신규 설계 조건 · 검토 초안**

같은 전력 경계에서 피크와 열 평형 후 처리량, 온도, 제한 시간, 유효 바이트당 에너지를 각각 기록한다.

## 근거와 적용 판본

[프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [SK hynix FMS 2026 HBF 및 V10 개발 발표](https://news.skhynix.com/en/hbf-at-fms-2026/)

## 기존 설계와의 관계

[need/heat](IP-hbf-heat.md) · [need/cattrip](IP-hbf-cattrip.md)

검토할 코드 · [rtl/hbf/hbf_therm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_therm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [TEMP](../fw/registers.md#temp) · [THCFG](../fw/registers.md#thcfg) · [THPER](../fw/registers.md#thper) · [THGAP](../fw/registers.md#thgap) · [TMON](../fw/registers.md#tmon)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-LIFE-03.md) → [hbf_mgt · not_run](PNR-hbf_mgt.md) / [package · external](PNR-package.md)

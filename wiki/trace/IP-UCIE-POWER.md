# Distinguish throttling from emergency shutdown

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-POWER` · [Guide](../guide.md) · [Design status](../../index.html)

If enabled, trigger each response and check how firmware records, limits and restores traffic during a thermal event.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-POWER)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-POWER → [V-UCIE-POWER](V-UCIE-POWER.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [optional](PNR-optional.md)

## Source and acceptance

[UCIe 3.0 §8.4 · PDF p.412](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.2.1 · PDF p.418](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.2.2 · PDF p.437](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-LINKFW.md) and [If selected](V-UCIE-POWER.md) for this requirement.

## 설계 기록 · 고속 제한과 비상 종료 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-POWER → [조건부](V-UCIE-POWER.md)

**신규 설계 조건 · 검토 초안**

관리 기능을 채택할 경우 Fast Throttle과 Emergency Shutdown을 구별하고 HBF 온도 제한·복구 정책과 연결한다.

## 근거와 적용 판본

[UCIe §8.4 · p.412](UCIe-8.md) · [UCIe §8.4.2.1 · p.418](UCIe-8.md) · [UCIe §8.4.2.2 · p.437](UCIe-8.md)

## 기존 설계와의 관계

[need/heat](IP-hbf-heat.md) · [need/cattrip](IP-hbf-cattrip.md)

검토할 코드 · [rtl/hbf/hbf_therm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_therm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [THCFG](../fw/registers.md#thcfg) · [TEMP](../fw/registers.md#temp) · [ISTAT](../fw/registers.md#istat)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-POWER.md) → [hbf_mgt · not_run](PNR-hbf_mgt.md) / [optional · unallocated](PNR-optional.md)

# Bring each channel to Ready

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-hbf-power_up` · [Guide](../guide.md) · [Design status](../../index.html)

Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup.

**Original review note** · A startup test stopped before the link was ready. Later startup tests covered a narrower setup. Repeat the original sequence across the stack.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/power_up)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-hbf-power_up → [V-hbf-power_up](V-hbf-power_up.md)

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md) · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_requirements.toml L279](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L279) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.81](../../raw/hbf.pdf#page=81) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.83](../../raw/hbf.pdf#page=83) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Review the [subsystem test](SS-POWER.md) and [Blocked](V-hbf-power_up.md) for this requirement.

## 29 December engineering test

**Scenario passed** · The power sequence, missing-step checks and READY tests passed. Two real channel RTL instances reached READY 144,400 ns after link startup in the reduced integration setup.

**Still open** · Validate real supply ramps, clock tolerances, voltage corners and production channel geometry.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 전원 인가와 READY 진입

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `need/power_up` → [검증 blocked](V-hbf-power_up.md)

## 판정할 조건

허용 전원 및 리셋 순서를 시도하여 READY와 실제 거래 가능 시점을 확인한다. 기동 교착 또는 준비 전 수락은 0건이어야 한다.

## 출처

ontology/hbf_requirements.toml:279

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19, 20, 80, 82, 83, 84

## 구현 기준선

`full` · 전압 준비·초기화·리셋 해제 순서를 제어한다. 베이스 다이 READY와 링크 준비를 구분한다.

- [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160)
- [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614)
- [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)

## 추적

[시험·증거·보류 사유](V-hbf-power_up.md) → [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [hbf_boot · accepted](PNR-hbf_boot.md)

## FW 레지스터

[BUCSTS](../fw/registers.md#bucsts) · [STAT](../fw/registers.md#stat)

## 관련 신규 조건

[UCIE-GATE](IP-UCIE-GATE.md) · [UCIE-CLOCK](IP-UCIE-CLOCK.md)

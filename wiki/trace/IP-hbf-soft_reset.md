# Restart a channel from firmware

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-hbf-soft_reset` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise each supported BUCR reset. Check pending requests, retained data, link recovery and the first operation after restart.

**Original review note** · The original startup test blocked reset verification. Repeat it with traffic in flight and check each channel after reset.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/soft_reset)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-hbf-soft_reset → [V-hbf-soft_reset](V-hbf-soft_reset.md)

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_requirements.toml L273](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L273) · [HBF 0.7.0 p.73](../../raw/hbf.pdf#page=73)

Review the [subsystem test](SS-POWER.md) and [Blocked](V-hbf-soft_reset.md) for this requirement.

## 29 December engineering test

**Scenario passed** · The three BUCR types, resets with pending commands, warm reset and reset before READY passed in the recorded benches. The two-channel test read back data after reset.

**Still open** · Repeat at full scale with the target PHY and production flash timings.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 레지스터를 통한 리셋

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `need/soft_reset` → [검증 blocked](V-hbf-soft_reset.md)

## 판정할 조건

BUCR의 모든 지원 리셋 종류에서 명령 중단, 데이터 보존, 링크 재기동 및 정상 서비스 복귀를 반복 확인한다.

## 출처

ontology/hbf_requirements.toml:273

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 73

## 구현 기준선

`full` · 소프트웨어 요청으로 리셋을 분배한다. 링크 재기동 결함은 검증을 차단한다.

- [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)

## 추적

[시험·증거·보류 사유](V-hbf-soft_reset.md) → [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

## FW 레지스터

[BUCR](../fw/registers.md#bucr)

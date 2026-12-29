# Correct recoverable errors and report lost data

**Micro Architecture Planning** · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`IP-hbf-ecc` · [Guide](../guide.md) · [Design status](../../index.html)

Return the original data within the correction limit. Report an uncorrectable read reliably and back the residual error target with measurements.

**Original review note** · Moving a page during a retry caused the controller to report good data as lost. Verify the page version across retries.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/ecc)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → IP-hbf-ecc → [V-hbf-ecc](V-hbf-ecc.md)

Physical design · [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_requirements.toml L136](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L136) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-ECC.md) and [Blocked](V-hbf-ecc.md) for this requirement.

## 29 December engineering test

**Partial** · The channel corrected the retry sequence and passed the read status and lost-page tests. No healthy page was retired in the directed rewrite cases.

**Still open** · Measure residual errors and retention on selected NAND. The KV260 emulates the sense result.

[Run evidence](../../runs/2026-12-29-retry/README.md#retry) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · Verilator | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 오류 정정과 비트 손실률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → `need/ecc` → [검증 blocked](V-hbf-ecc.md)

## 판정할 조건

정정 범위 안에서는 원 데이터와 동일하고 초과 시 유실을 보고한다. 목표 오류율의 통계 근거와 재시도·페이지 이동 시 유실 보고를 확인한다.

## 출처

ontology/hbf_requirements.toml:136

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19, 57

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`full` · BCH 인코더와 디코더가 정정 횟수와 출력을 전달한다. 페이지 이동 중 허위 유실과 매체 오류율 근거는 별도로 검토한다.

- [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- [rtl/hbf_ecc/bch_enc.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_ecc/bch_enc.sv#L1)

## 추적

[시험·증거·보류 사유](V-hbf-ecc.md) → [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

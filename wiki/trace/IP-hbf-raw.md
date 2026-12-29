# Read the latest write to an address

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md)

`IP-hbf-raw` · [Guide](../guide.md) · [Design status](../../index.html)

Return the new data or report a pending write with 0xA. Never return an older copy as a successful read.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/raw)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → IP-hbf-raw → [V-hbf-raw](V-hbf-raw.md)

Physical design · [hbf_rd_dir](PNR-hbf_rd_dir.md) · [hbf_route](PNR-hbf_route.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_requirements.toml L96](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L96) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59)

Review the [subsystem test](SS-READ.md) and [Needs evidence](V-hbf-raw.md) for this requirement.

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 쓰기 후 읽기의 일관성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → `need/raw` → [검증 gap](V-hbf-raw.md)

## 판정할 조건

같은 페이지의 읽기와 쓰기를 교차한다. 완료 쓰기는 후속 읽기에 반영되고 선행 읽기는 뒤따른 쓰기로 값이 바뀌지 않아야 한다.

## 출처

ontology/hbf_requirements.toml:96

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 58, 59

## 관련 설계 노트

- [읽기 도중 매핑 변경과 쓰기 지연](../retry.md) · HBF p. 19, 41, 60

## 구현 기준선

`partial` · 대기와 포워딩 경로가 있으나 버퍼 대기 읽기 및 분할 쓰기가 겹칠 때 사양 편차가 있다.

- [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386)
- [rtl/hbf/hbf_wr_core.sv L175](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_core.sv#L175)

## 추적

[시험·증거·보류 사유](V-hbf-raw.md) → [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## FW 레지스터

[BLKCFG](../fw/registers.md#blkcfg)

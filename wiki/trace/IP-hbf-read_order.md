# Return reads in order for each ID

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`IP-hbf-read_order` · [Guide](../guide.md) · [Design status](../../index.html)

Keep the original order for requests that share an ID. Independent IDs may finish in a different order.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/read_order)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → IP-hbf-read_order → [V-hbf-read_order](V-hbf-read_order.md)

Physical design · [hbf_rd_port](PNR-hbf_rd_port.md)

## Source and acceptance

[hbf_requirements.toml L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L78) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115)

Review the [subsystem test](SS-READ.md) and [Needs evidence](V-hbf-read_order.md) for this requirement.

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 동일 ID의 읽기 응답 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → `need/read_order` → [검증 gap](V-hbf-read_order.md)

## 판정할 조건

동일 ID는 수락 순서와 버스트 순서를 보존한다. 독립 ID의 적중은 순서 위반이 없는 경우 선행 미스가 있어도 즉시 서비스한다.

## 출처

ontology/hbf_requirements.toml:78

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 42, 57, 115

## 구현 기준선

`partial` · 동일 ID 충돌을 처리하지만 다른 ID의 선행 미스가 캐시 적중을 지연시키는 편차가 있다.

- [rtl/hbf/hbf_rd_port.sv L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L172)
- [rtl/hbf/hbf_rd_port.sv L218](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L218)

## 추적

[시험·증거·보류 사유](V-hbf-read_order.md) → [hbf_rd_port · accepted](PNR-hbf_rd_port.md)

# Keep each read inside one page

`IP-hbf-read_sizes` · [Guide](../guide.md) · [Design status](../../index.html)

Accept aligned reads from 64 bytes to 4 KiB in 64-byte steps. Reject a burst that crosses a 4 KiB page boundary.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/read_sizes)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → IP-hbf-read_sizes → [V-hbf-read_sizes](V-hbf-read_sizes.md)

Physical design · [hbf_rd_port](PNR-hbf_rd_port.md)

## Source and acceptance

[hbf_requirements.toml L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L34) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56)

Review the [subsystem test](SS-READ.md) and [Passed](V-hbf-read_sizes.md) for this requirement.

## Read directory measurements · 2026-12-30

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [Verilator](../../runs/2026-12-30-directory/sim/read.log) | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [Verilator](../../runs/2026-12-30-directory/sim/latency.log) | At idle, a cold 4 KiB read completed in 149 ns after subtracting the modeled 2,000 ns sense time. | 1/1 suite |

[RTL, configuration and limits](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 64 B 단위의 페이지 내 읽기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → `need/read_sizes` → [검증 pass](V-hbf-read_sizes.md)

## 판정할 조건

64 B 정렬, 1~64 beat, 4 KiB 페이지 내의 읽기는 비트 일치와 마지막 RLAST를 보장한다. 비정렬·경계 초과는 0x3으로 거부한다.

## 출처

ontology/hbf_requirements.toml:34

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 16, 42, 56

## 구현 기준선

`full` · 하위 주소, 마지막 비트 위치와 길이를 검사하고 마지막 전송에서 RLAST를 만든다.

- [rtl/hbf/hbf_rd_port.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L162)
- [rtl/hbf/hbf_rd_port.sv L169](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L169)
- [rtl/hbf/hbf_rd_port.sv L366](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L366)

## 추적

[시험·증거·보류 사유](V-hbf-read_sizes.md) → [hbf_rd_port · accepted](PNR-hbf_rd_port.md)

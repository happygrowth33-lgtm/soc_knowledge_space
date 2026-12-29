# Build a full page from smaller writes

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`IP-hbf-write_sizes` · [Guide](../guide.md) · [Design status](../../index.html)

Assemble aligned 64-byte to 4 KiB fragments into a single page. Reject bad addresses, lengths and end markers without saving any of the rejected data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_sizes)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-write_sizes → [V-hbf-write_sizes](V-hbf-write_sizes.md)

Physical design · [hbf_wr_dir](PNR-hbf_wr_dir.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[hbf_requirements.toml L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L40) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.113](../../raw/hbf.pdf#page=113) · [HBF 0.7.0 p.114](../../raw/hbf.pdf#page=114)

Review the [subsystem test](SS-WRITE.md) and [Needs evidence](V-hbf-write_sizes.md) for this requirement.

## 설계 기록 · 64 B 조각을 모아 4 KiB 쓰기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/write_sizes` → [검증 gap](V-hbf-write_sizes.md)

## 판정할 조건

64 B~4 KiB의 정렬 조각을 완전한 페이지로 모은다. 잘못된 길이·주소·WLAST를 검출하고 거부된 데이터가 기록되지 않아야 한다.

## 출처

ontology/hbf_requirements.toml:40

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 42, 58, 112, 113, 114

## 구현 기준선

`partial` · AWLEN과 주소 경계를 검사하지만 AWLEN과 다른 WLAST를 독립 검사하지 않는다.

- [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190)
- [rtl/hbf/hbf_wr_in.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_in.sv#L105)

## 추적

[시험·증거·보류 사유](V-hbf-write_sizes.md) → [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

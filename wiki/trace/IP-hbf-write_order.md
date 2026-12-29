# Write the pages of a block in sequence

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-hbf-write_order` · [Guide](../guide.md) · [Design status](../../index.html)

Start at page zero. Report 0x2 for a page already written and 0x6 for a skipped page, with the correct detail code.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_order)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-write_order → [V-hbf-write_order](V-hbf-write_order.md)

Physical design · [hbf_dat](PNR-hbf_dat.md) · [hbf_blk](PNR-hbf_blk.md)

## Source and acceptance

[hbf_requirements.toml L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L116) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Review the [subsystem test](SS-WRITE.md) and [Needs evidence](V-hbf-write_order.md) for this requirement.

## 설계 기록 · 블록 내 페이지 쓰기 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/write_order` → [검증 gap](V-hbf-write_order.md)

## 판정할 조건

블록 내부의 4 KiB 페이지를 순서대로 쓴다. 중복·건너뛰기·거부된 페이지 0 이후 요청은 지정 오류 정보까지 일치해야 한다.

## 출처

ontology/hbf_requirements.toml:116

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 58, 61, 115, 121, 122

## 구현 기준선

`partial` · 페이지 0과 지우기 처리는 있으나 거부된 첫 페이지 뒤의 오류 정보에 편차가 있다.

- [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)
- [rtl/hbf/hbf_blk_eng.sv L1238](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1238)
- [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)

## 추적

[시험·증거·보류 사유](V-hbf-write_order.md) → [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md)

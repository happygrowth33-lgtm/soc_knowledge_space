# Limit the number of unfinished writes

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`IP-hbf-pending` · [Guide](../guide.md) · [Design status](../../index.html)

Fill the available slots, reject the next page with 0x4 and check that a completed page releases one slot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/pending)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-pending → [V-hbf-pending](V-hbf-pending.md)

Physical design · [hbf_wr_dir](PNR-hbf_wr_dir.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[hbf_requirements.toml L110](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L110) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Review the [subsystem test](SS-WRITE.md) and [Needs evidence](V-hbf-pending.md) for this requirement.

## 설계 기록 · 보류할 수 있는 쓰기 수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/pending` → [검증 gap](V-hbf-pending.md)

## 판정할 조건

설정 한도 직전·도달·초과·해제에서 미완료 페이지 수, 거부 응답 및 슬롯 회수를 확인한다. 허용량 초과 수락은 0건이어야 한다.

## 출처

ontology/hbf_requirements.toml:110

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 58, 61, 121, 122

## 구현 기준선

`full` · 사용 중인 장치 단위 수와 설정 한도를 비교하고 초과 수락을 제어한다.

- [rtl/hbf/hbf_csr_regs.sv L231](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L231)
- [rtl/hbf/hbf_wr_dir.sv L649](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L649)

## 추적

[시험·증거·보류 사유](V-hbf-pending.md) → [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

## FW 레지스터

[MAXDLU](../fw/registers.md#maxdlu) · [WRCFG](../fw/registers.md#wrcfg)

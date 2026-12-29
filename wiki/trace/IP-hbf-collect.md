# Handle an incomplete page write

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`IP-hbf-collect` · [Guide](../guide.md) · [Design status](../../index.html)

Program a complete page once. If the timer expires before the last fragment arrives, return 0x5 and handle later pages in the right order.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/collect)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-collect → [V-hbf-collect](V-hbf-collect.md)

Physical design · [hbf_wr_dir](PNR-hbf_wr_dir.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[hbf_requirements.toml L104](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L104) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Review the [subsystem test](SS-WRITE.md) and [Passed](V-hbf-collect.md) for this requirement.

## 설계 기록 · 쓰기 조각 수집과 시간 제한

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/collect` → [검증 pass](V-hbf-collect.md)

## 판정할 조건

4 KiB의 모든 조각을 기한 내 받으면 한 번 기록한다. 시간 초과 시 해당 페이지는 0x5, 대기 중인 후속 페이지는 0x6 정보 1을 반환하고 전체 재요청은 성공해야 한다.

## 출처

ontology/hbf_requirements.toml:104

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 58, 61, 122

## 구현 기준선

`full` · 조각별 수신 비트와 타이머를 사용해 페이지 완성과 기한 초과를 구분한다.

- [rtl/hbf/hbf_wr_dir.sv L180](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L180)
- [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190)

## 추적

[시험·증거·보류 사유](V-hbf-collect.md) → [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

## FW 레지스터

[TMR0](../fw/registers.md#tmr0) · [MAXDLU](../fw/registers.md#maxdlu) · [WRCFG](../fw/registers.md#wrcfg)

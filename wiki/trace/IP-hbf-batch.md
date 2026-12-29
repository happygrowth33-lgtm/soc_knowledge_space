# Let a batch request release waiting reads

**Micro Architecture Planning** · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`IP-hbf-batch` · [Guide](../guide.md) · [Design status](../../index.html)

A batch hint should release pending reads across ports and planes without waiting for the timer. Without a hint, honor the configured delay.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/batch)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → IP-hbf-batch → [V-hbf-batch](V-hbf-batch.md)

Physical design · [hbf_rd_core](PNR-hbf_rd_core.md)

## Source and acceptance

[hbf_requirements.toml L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L72) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57)

Review the [subsystem test](SS-READ.md) and [Needs evidence](V-hbf-batch.md) for this requirement.

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 같은 페이지의 읽기 묶음

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → `need/batch` → [검증 gap](V-hbf-batch.md)

## 판정할 조건

묶음 힌트는 타이머를 기다리지 않고 다른 포트·플레인의 대기 중인 일반 읽기도 포함한다. 힌트가 없을 때에는 설정한 대기 창을 지킨다.

## 출처

ontology/hbf_requirements.toml:72

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 57

## 구현 기준선

`partial` · 묶음 기동 로직이 있지만 버퍼 부족 및 선행 거부 요청에서 타이머를 기다리는 예외가 남아 있다.

- [rtl/hbf/hbf_rd_sense.sv L159](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L159)
- [rtl/hbf/hbf_rd_sense.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L160)

## 추적

[시험·증거·보류 사유](V-hbf-batch.md) → [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)

## FW 레지스터

[TMR1](../fw/registers.md#tmr1)

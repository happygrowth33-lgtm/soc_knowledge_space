# Notify the host when a channel needs attention

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`IP-hbf-irq` · [Guide](../guide.md) · [Design status](../../index.html)

Trigger each interrupt source alone and in combination. Check masking, clearing and events that arrive while firmware services the interrupt.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/irq)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-irq → [V-hbf-irq](V-hbf-irq.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L259) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55)

Review the [subsystem test](SS-MGMT.md) and [Needs evidence](V-hbf-irq.md) for this requirement.

## 설계 기록 · 호스트 인터럽트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/irq` → [검증 gap](V-hbf-irq.md)

## 판정할 조건

각 이벤트를 단독·동시로 주입하고 마스크 설정과 상태 지우기 전후의 IRQ, 재발생, 해제 시점을 확인한다.

## 출처

ontology/hbf_requirements.toml:259

## 구현 기준선

`full` · 상태와 마스크를 결합해 IRQ를 생성한다.

- [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- [rtl/hbf/hbf_csr_regs.sv L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L204)

## 추적

[시험·증거·보류 사유](V-hbf-irq.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[ISTAT](../fw/registers.md#istat) · [IMASK](../fw/registers.md#imask)

## 관련 신규 조건

[NAND-LIFE-04](IP-NAND-LIFE-04.md) · [UCIE-LOG](IP-UCIE-LOG.md) · [UCIE-ENUM](IP-UCIE-ENUM.md)

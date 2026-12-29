# Discover optional PCIe control paths safely

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-ENUM` · [Guide](../guide.md) · [Design status](../../index.html)

Check the register locations and interrupts for the chosen enumeration scheme. Firmware must never write through a missing capability.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-ENUM)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-ENUM → [V-UCIE-ENUM](V-UCIE-ENUM.md)

Physical design · [optional](PNR-optional.md) · [software](PNR-software.md)

## Source and acceptance

[UCIe 3.0 §9.4 · PDF p.459](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.2 · PDF p.480](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.7 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.8 · PDF p.520](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.1 · PDF p.582](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.2 · PDF p.582](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.3 · PDF p.584](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-LINKFW.md) and [If selected](V-UCIE-ENUM.md) for this requirement.

## 설계 기록 · 선택 열거·인터럽트와 UEDT

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-ENUM → [조건부](V-UCIE-ENUM.md)

**신규 설계 조건 · 검토 초안**

PCIe 트리나 UEDT를 선택하면 해당 발견 정보, DVSEC 로케이터와 MSI 계열 인터럽트를 적용한 구성에서 검증한다.

## 근거와 적용 판본

[UCIe §9.4 · p.459–461](UCIe-9.md) · [UCIe §9.5.1 · p.462–463](UCIe-9.md) · [UCIe §9.5.2 · p.480](UCIe-9.md) · [UCIe §9.6 · p.519](UCIe-9.md) · [UCIe §9.7 · p.519](UCIe-9.md) · [UCIe §9.8 · p.520](UCIe-9.md) · [UCIe §A.1 · p.582](UCIe-A.md) · [UCIe §A.2 · p.582–583](UCIe-A.md) · [UCIe §A.3 · p.584](UCIe-A.md)

## 기존 설계와의 관계

[ucie/1012](IP-ucie-1012.md) · [need/irq](IP-hbf-irq.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-ENUM.md) → [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md)

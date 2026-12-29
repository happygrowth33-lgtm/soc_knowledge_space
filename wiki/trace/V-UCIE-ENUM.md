# Discover optional PCIe control paths safely

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`V-UCIE-ENUM` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the register locations and interrupts for the chosen enumeration scheme. Firmware must never write through a missing capability.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-ENUM)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-ENUM](IP-UCIE-ENUM.md) → V-UCIE-ENUM

## Source and evidence

[UCIe 3.0 §9.4 · PDF p.459](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.2 · PDF p.480](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.7 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.8 · PDF p.520](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.1 · PDF p.582](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.2 · PDF p.582](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A.3 · PDF p.584](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link management](SS-LINKFW.md)

### Physical targets

[optional](PNR-optional.md) · Unassigned<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · 선택 열거·인터럽트와 UEDT

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-ENUM](IP-UCIE-ENUM.md) → V-UCIE-ENUM

**신규 검증 · 조건부**

Streaming 전용 FW 경로는 PCIe 계층 열거를 가정하지 않는다.

## 시험과 합격 기준

발견된 베이스와 길이가 실제 블록에 대응하는지 확인한다. 미채택 경로에서 FW가 가상 주소에 쓰는 경우 실패다.

## 기존 시험을 조사할 출발점

[ucie/1012](V-ucie-1012.md) · [need/irq](V-hbf-irq.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

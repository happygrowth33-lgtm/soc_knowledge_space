# Read link status before issuing a command

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`V-UCIE-CSR` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the channel connection at 0x8000. At 0x8004 distinguish ready, down, error, busy and the last response before using the data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CSR)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-CSR](IP-UCIE-CSR.md) → V-UCIE-CSR

## Source and evidence

[UCIe 3.0 §9.5.1.5 · PDF p.468](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.23 · PDF p.493](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.24 · PDF p.495](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.5 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link management](SS-LINKFW.md)

### Physical targets

[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · 링크 제어와 원인 캡처

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-CSR](IP-UCIE-CSR.md) → V-UCIE-CSR

**신규 검증 · 시험 예정**

이 주소는 내부 제어기 정의다. UCIe DVSEC 오프셋을 직접 쓰지 않는다.

## 시험과 합격 기준

기동 직후, reset, retrain, 장애 시 스냅샷을 RTL과 비교한다. 연결 이전의 미유효 읽기나 이미 진행 중인 명령을 새 성공으로 판단하면 실패다.

## 기존 시험을 조사할 출발점

[ucie/971](V-ucie-971.md) · [need/sideband](V-hbf-sideband.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

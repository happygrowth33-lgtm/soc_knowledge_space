# Find out what the link actually supports

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`V-UCIE-DISC` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the reported link capability with the format both ends selected. Confirm how firmware reaches the standard registers from the local address map.

**Original review note** · Map the project registers to the standard Link Capability fields.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-DISC)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-DISC](IP-UCIE-DISC.md) → V-UCIE-DISC

## Source and evidence

[UCIe 3.0 §9.0 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.1 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.2 · PDF p.457](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.3 · PDF p.457](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1.4 · PDF p.466](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1.6 · PDF p.470](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.1 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.14 · PDF p.490](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.15 · PDF p.490](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.22 · PDF p.492](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [Link management](SS-LINKFW.md)

### Physical targets

[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · Streaming 소프트웨어 발견 경로

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-DISC](IP-UCIE-DISC.md) → V-UCIE-DISC

**신규 검증 · 차단**

프로젝트 전용 CSR과 표준 Link Capability의 대응표가 필요하다.

## 시험과 합격 기준

발견 경로별 읽기 결과를 비교한다. 지원하지 않는 레지스터를 0이나 1의 고정 데이터만으로 성공 처리하지 않는다.

## 기존 시험을 조사할 출발점

[ucie/1012](V-ucie-1012.md) · [ucie/995](V-ucie-995.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

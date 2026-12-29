# Advertise only the management features in use

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`V-UCIE-MGMT` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check which management, debug and early download paths are present. Unsupported requests must leave the link and device state unchanged.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-MGMT)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-MGMT](IP-UCIE-MGMT.md) → V-UCIE-MGMT

## Source and evidence

[UCIe 3.0 §2.5 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.8 · PDF p.182](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.4 · PDF p.291](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.5 · PDF p.293](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.6 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.1 · PDF p.303](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.2 · PDF p.361](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.3 · PDF p.391](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.1 · PDF p.412](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link management](SS-LINKFW.md)

### Physical targets

[optional](PNR-optional.md) · Unassigned<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · 관리 프로토콜과 UDA 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-MGMT](IP-UCIE-MGMT.md) → V-UCIE-MGMT

**신규 검증 · 조건부**

HBF Streaming 구현과 관리 기능의 범위가 다르다.

## 시험과 합격 기준

상대 능력 유무, 관리 경로 설정 실패, 정상 데이터와 관리 트래픽 동시 전송을 시험하고 미지원 요청의 영향을 기록한다.

## 기존 시험을 조사할 출발점

[need/sideband](V-hbf-sideband.md) · [need/admin_feature](V-hbf-admin_feature.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

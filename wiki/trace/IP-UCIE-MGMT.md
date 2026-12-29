# Advertise only the management features in use

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-MGMT` · [Guide](../guide.md) · [Design status](../../index.html)

Check which management, debug and early download paths are present. Unsupported requests must leave the link and device state unchanged.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-MGMT)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-MGMT → [V-UCIE-MGMT](V-UCIE-MGMT.md)

Physical design · [optional](PNR-optional.md) · [software](PNR-software.md)

## Source and acceptance

[UCIe 3.0 §2.5 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.8 · PDF p.182](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.4 · PDF p.291](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.5 · PDF p.293](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.6 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.1 · PDF p.303](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.2 · PDF p.361](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.3 · PDF p.391](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.1 · PDF p.412](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-LINKFW.md) and [If selected](V-UCIE-MGMT.md) for this requirement.

## 설계 기록 · 관리 프로토콜과 UDA 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-MGMT → [조건부](V-UCIE-MGMT.md)

**신규 설계 조건 · 검토 초안**

관리 전송, MPM·MTP, UDA와 조기 FW 다운로드는 채택한 기능 목록을 별도로 광고한다. 미지원 메시지가 관리 상태를 바꾸지 않도록 한다.

## 근거와 적용 판본

[UCIe §2.5 · p.57](UCIe-2.md) · [UCIe §4.8 · p.182–183](UCIe-4.md) · [UCIe §7.1.2.4 · p.291](UCIe-7.md) · [UCIe §7.1.2.5 · p.293](UCIe-7.md) · [UCIe §7.1.2.6 · p.297](UCIe-7.md) · [UCIe §8.1 · p.303](UCIe-8.md) · [UCIe §8.2 · p.361](UCIe-8.md) · [UCIe §8.3 · p.391](UCIe-8.md) · [UCIe §8.4.1 · p.412](UCIe-8.md)

## 기존 설계와의 관계

[need/sideband](IP-hbf-sideband.md) · [need/admin_feature](IP-hbf-admin_feature.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-MGMT.md) → [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md)

# Use the private retry extension only by agreement

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-VENDOR` · [Guide](../guide.md) · [Design status](../../index.html)

Test new, old and standard partners. Clear the private mode on restart and use it only when both ends support the same version.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-VENDOR)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-VENDOR → [V-UCIE-VENDOR](V-UCIE-VENDOR.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.2 · PDF p.275](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-REPLAY.md) and [If selected](V-UCIE-VENDOR.md) for this requirement.

## 설계 기록 · 전용 순번 확장의 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-VENDOR → [조건부](V-UCIE-VENDOR.md)

**신규 설계 조건 · 검토 초안**

양단이 동일한 확장을 확인한 경우에만 두 패딩 바이트의 순번 방식을 사용한다. 초기화마다 전용 상태를 무효화한다.

## 근거와 적용 판본

[UCIe §3.2.1.2 · p.63–70](UCIe-3.md) · [UCIe §3.7 · p.92](UCIe-3.md) · [UCIe §7.1.2.2 · p.275–282](UCIe-7.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1004](IP-ucie-1004.md) · [ucie/1014](IP-ucie-1014.md)

검토할 코드 · [rtl/ucie/ucie_adapter_sb.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_sb.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-VENDOR.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

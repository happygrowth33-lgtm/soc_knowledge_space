# Pause transfers at a clean boundary

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`IP-UCIE-STALL` · [Guide](../guide.md) · [Design status](../../index.html)

Check the stall handshake on FDI and RDI for each transition. Keep valid and ready-to-send signals low while the upper layer acknowledges the stall.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-STALL)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → IP-UCIE-STALL → [V-UCIE-STALL](V-UCIE-STALL.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md)

## Source and acceptance

[UCIe 3.0 §10.3 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5 · PDF p.575](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-IFACE.md) and [Test planned](V-UCIE-STALL.md) for this requirement.

## 설계 기록 · Stall 요청·승인과 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → UCIE-STALL → [시험 예정](V-UCIE-STALL.md)

**신규 설계 조건 · 검토 초안**

FDI·RDI, 모드·목적 상태별로 허용된 Stallreq/Ack 순서를 적용한다. 승인 중 lp_valid와 lp_irdy는 비활성으로 유지한다.

## 근거와 적용 판본

[UCIe §10.3 · p.559](UCIe-10.md) · [UCIe §10.3.2 · p.563–564](UCIe-10.md) · [UCIe §10.3.3 · p.564–565](UCIe-10.md) · [UCIe §10.3.5 · p.575](UCIe-10.md)

## 기존 설계와의 관계

[ucie/999](IP-ucie-999.md) · [ucie/999_3](IP-ucie-999_3.md)

검토할 코드 · [rtl/ucie/ucie_adapter.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-STALL.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md)

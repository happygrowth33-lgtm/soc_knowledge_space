# Wait for the protocol receiver to be ready

`V-UCIE-FDI` · [Guide](../guide.md) · [Design status](../../index.html)

Delay the receiver handshake during startup. Demonstrate that the first flit reaches the protocol layer once and only after it can accept data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-FDI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [IP-UCIE-FDI](IP-UCIE-FDI.md) → V-UCIE-FDI

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md)

## 설계 기록 · FDI 기동과 수신 활성화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [UCIE-FDI](IP-UCIE-FDI.md) → V-UCIE-FDI

**신규 검증 · 시험 예정**

FDI 준비 상태와 링크 기동 상태를 독립 관찰한다.

## 시험과 합격 기준

프로토콜 준비를 지연시키며 wake와 클록 요청과 상태 전이를 순열 시험한다. 조기 수신·중복 거래 0건을 요구한다.

## 기존 시험을 조사할 출발점

[ucie/1064](V-ucie-1064.md) · [ucie/1314](V-ucie-1314.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md)

[상태 해석](../method.md)

# Decline configurations this design does not support

`V-UCIE-SCOPE` · [Guide](../guide.md) · [Design status](../../index.html)

Offer only incompatible modes such as x32 or PCIe-only traffic. The HBF link must never advertise a false match or start a transfer.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SCOPE)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [IP-UCIE-SCOPE](IP-UCIE-SCOPE.md) → V-UCIE-SCOPE

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [optional](PNR-optional.md)

## 설계 기록 · 비채택 구성의 광고 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [UCIE-SCOPE](IP-UCIE-SCOPE.md) → V-UCIE-SCOPE

**신규 검증 · 시험 예정**

기능 제외는 이번 설계 제안이며 규격의 일괄 면제 선언이 아니다.

## 시험과 합격 기준

x32 전용 상대, PCIe·CXL.io DLLP 등 비채택 조합을 제시한다. 허위 광고·합의·잘못된 트래픽 개시가 0건인지 확인한다.

## 기존 시험을 조사할 출발점

[ucie/995](V-ucie-995.md) · [need/phy](V-hbf-phy.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [optional · unallocated](PNR-optional.md)

[상태 해석](../method.md)

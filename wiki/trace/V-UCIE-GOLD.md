# Test the adapter against an independent partner

`V-UCIE-GOLD` · [Guide](../guide.md) · [Design status](../../index.html)

Run normal, error and recovery traffic in both directions. Separate adapter compliance from the HBF protocol tests above it.

**Review note** · Loopback and the KV260 exercise one implementation. The compliance test needs an independent reference die.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-GOLD)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [IP-UCIE-GOLD](IP-UCIE-GOLD.md) → V-UCIE-GOLD

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [system](PNR-system.md)

## 설계 기록 · 독립 상대와 어댑터 준수 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [UCIE-GOLD](IP-UCIE-GOLD.md) → V-UCIE-GOLD

**신규 검증 · 차단**

동일 RTL 루프백과 KV260 진단만으로 Golden Die 적합성을 입증할 수 없다.

## 시험과 합격 기준

지원 형식에서 양방향 정상·오류·복구를 대조한다. HBF 프로토콜 자체는 별도 AoU 시험으로 판정한다.

## 기존 시험을 조사할 출발점

[ucie/1014](V-ucie-1014.md) · [ucie/999_2](V-ucie-999_2.md) · [ucie/3366.1](V-ucie-3366.1.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [system · external](PNR-system.md)

[상태 해석](../method.md)

# Handle requests to save power

`V-UCIE-PM` · [Guide](../guide.md) · [Design status](../../index.html)

The current adapter declines L1 and L2. Verify that the partner receives the refusal and outstanding traffic can continue.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-PM)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-PM](IP-UCIE-PM.md) → V-UCIE-PM

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## 설계 기록 · L1·L2 진입과 거절

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-PM](IP-UCIE-PM.md) → V-UCIE-PM

**신규 검증 · 조건부**

현재 어댑터는 L1·L2를 거절한다. 채택 범위 확인이 필요하다.

## 시험과 합격 기준

상대 요청과 진행 거래를 교차한다. 교착·데이터 유실을 허용하지 않고 채택한 상태만 진입한다.

## 기존 시험을 조사할 출발점

[ucie/999_3](V-ucie-999_3.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

[상태 해석](../method.md)

# Keep outstanding requests safe during retraining

`V-UCIE-STATE` · [Guide](../guide.md) · [Design status](../../index.html)

Force retraining from either end during traffic. Complete each request once or report its failure. Reject stale responses after a new session starts.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-STATE)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-STATE](IP-UCIE-STATE.md) → V-UCIE-STATE

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## 설계 기록 · 재훈련과 세션 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-STATE](IP-UCIE-STATE.md) → V-UCIE-STATE

**신규 검증 · 시험 예정**

재훈련과 새 세션을 구분한다.

## 시험과 합격 기준

어댑터·PHY·상대·속도 변경의 Retrain 요청을 교차하고 LinkError·LinkReset·Disabled 처리를 대조한다. 거래의 단일 완료 또는 명시적 실패, 복구 후 옛 응답 차단을 확인한다.

## 기존 시험을 조사할 출발점

[ucie/999](V-ucie-999.md) · [ucie/971](V-ucie-971.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)

[상태 해석](../method.md)

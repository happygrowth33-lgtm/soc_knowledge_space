# Measure signal margin at 32 GT/s

`V-UCIE-TXRX` · [Guide](../guide.md) · [Design status](../../index.html)

At the specified minimum swing with equalization enabled, test each lane against the 40 mV by 0.65 UI eye mask across operating corners.

**Review note** · We need an analog PHY model and physical measurements.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-TXRX)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [IP-UCIE-TXRX](IP-UCIE-TXRX.md) → V-UCIE-TXRX

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## 설계 기록 · 전기 송수신과 등화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [UCIE-TXRX](IP-UCIE-TXRX.md) → V-UCIE-TXRX

**신규 검증 · 차단**

아날로그 PHY 모델과 실물 측정이 필요하다.

## 시험과 합격 기준

추출 채널과 실측 파형에서 각 레인의 전압·타이밍·아이 여유를 보고한다. 표 5-15의 최소 Tx 스윙·등화 조건에서 40 mV × 0.65 UI 마스크 위반은 0건이어야 한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

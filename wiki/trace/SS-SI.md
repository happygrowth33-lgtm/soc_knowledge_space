# Signal integrity

`SS-SI` · [Guide](../guide.md) · [Design status](../../index.html)

Measure clock, power, receive margin and bit errors at the same speed on the same package.

SoC requirement · [SOC-10](SOC-10.md)

| Requirement | Review |
| --- | --- |
| [Match the x64 bump map at both ends](IP-UCIE-BUMP.md) | [Blocked](V-UCIE-BUMP.md) |
| [Measure signal margin at 32 GT/s](IP-UCIE-TXRX.md) | [Blocked](V-UCIE-TXRX.md) |
| [Keep the first and last transfers intact](IP-UCIE-CLOCK.md) | [Blocked](V-UCIE-CLOCK.md) |
| [Measure the sideband at the receiver](IP-UCIE-SBPHY.md) | [Blocked](V-UCIE-SBPHY.md) |
| [Measure the raw link error rate](IP-UCIE-BER.md) | [Blocked](V-UCIE-BER.md) |

## 설계 기록 · 전기 계층과 패키지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-SI

x64 범프·클록·전원·채널·수신 여유와 BER을 동일한 속도와 패키지 조건에서 확인한다.

5건 · 차단 5

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-BUMP](IP-UCIE-BUMP.md) | UCIe-A x64 패키지 연결 | unassessed | [차단](V-UCIE-BUMP.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-TXRX](IP-UCIE-TXRX.md) | 전기 송수신과 등화 | unassessed | [차단](V-UCIE-TXRX.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-CLOCK](IP-UCIE-CLOCK.md) | 클록·전원·유휴 상태 | unassessed | [차단](V-UCIE-CLOCK.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SBPHY](IP-UCIE-SBPHY.md) | 사이드밴드 전기 경계 | unassessed | [차단](V-UCIE-SBPHY.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-BER](IP-UCIE-BER.md) | BER 경계와 재전송 능력 | unassessed | [차단](V-UCIE-BER.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |

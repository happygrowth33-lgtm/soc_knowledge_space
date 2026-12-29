# Signal integrity

`SS-SI` · [Guide](../guide.md) · [Design status](../../index.html)

Measure clock, power, receive margin and bit errors at the same speed on the same package.

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-SI · [Open this subsystem](../../index.html#arch/SS-SI)

## Sources and test procedure

[HBF 0.7.0 p.79](../../raw/hbf.pdf#page=79) · [UCIe 3.0 §5.7.2 · PDF p.209](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Use the chosen x64 package at 32 GT/s with extracted routes and calibrated equipment. Vary clock, voltage and temperature and record raw errors per lane.

**Pass criterion** · Meet the applicable channel masks and justify the selected raw BER limit of 10⁻¹⁵ at the agreed confidence. A short test with no errors leaves this target open.

**Save for review** · Package revision, extracted channel, eye and jitter measurements, tested bits, error counts and confidence calculation

Example · [UCIE-BER](IP-UCIE-BER.md) → [Blocked](V-UCIE-BER.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed / [phy](PNR-phy.md) · External review

## Proposed tests · 5 requirements

5 blocked

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-BUMP](IP-UCIE-BUMP.md) | [UCIe 3.0 §5.0 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2 · PDF p.186](https://www.uciexpress.org/3-0-spec-download) · [+9 more](IP-UCIE-BUMP.md) | Check the package connections for opens, shorts and alignment. Compare the extracted channel loss and crosstalk at 32 GT/s with Table 5-17. | [Blocked](V-UCIE-BUMP.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-TXRX](IP-UCIE-TXRX.md) | [UCIe 3.0 §5.1.1 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3 · PDF p.190](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3.1 · PDF p.191](https://www.uciexpress.org/3-0-spec-download) · [+9 more](IP-UCIE-TXRX.md) | At the specified minimum swing with equalization enabled, test each lane against the 40 mV by 0.65 UI eye mask across operating corners. | [Blocked](V-UCIE-TXRX.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-CLOCK](IP-UCIE-CLOCK.md) | [UCIe 3.0 §4.1.3 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.4 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1.2 · PDF p.185](https://www.uciexpress.org/3-0-spec-download) · [+5 more](IP-UCIE-CLOCK.md) | Check skew, supply noise and clock gating at the electrical limits. Compare data and valid signals as the link enters and leaves idle. | [Blocked](V-UCIE-CLOCK.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-SBPHY](IP-UCIE-SBPHY.md) | [UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13.1 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [+3 more](IP-UCIE-SBPHY.md) | At 800 MT/s, check at least 200 ps of setup and hold around the falling edge. Exercise permitted requests while the main clock is stopped. | [Blocked](V-UCIE-SBPHY.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-BER](IP-UCIE-BER.md) | [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download) | Use the 10⁻¹⁵ limit for the 32 GT/s advanced package. Report bits tested, errors and confidence. Keep negotiated retry active until the next link initialization. | [Blocked](V-UCIE-BER.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review |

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

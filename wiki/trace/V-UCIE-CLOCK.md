# Keep the first and last transfers intact

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`V-UCIE-CLOCK` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check skew, supply noise and clock gating at the electrical limits. Compare data and valid signals as the link enters and leaves idle.

**Original review note** · We need power and clock models plus measurements on the target package.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-CLOCK)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [IP-UCIE-CLOCK](IP-UCIE-CLOCK.md) → V-UCIE-CLOCK

## Source and evidence

[UCIe 3.0 §4.1.3 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.4 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1.2 · PDF p.185](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.5 · PDF p.201](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.5.1 · PDF p.202](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.6 · PDF p.205](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.11 · PDF p.251](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.12 · PDF p.253](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Signal integrity](SS-SI.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · 클록·전원·유휴 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [UCIE-CLOCK](IP-UCIE-CLOCK.md) → V-UCIE-CLOCK

**신규 검증 · 차단**

전원망·클록 모델과 해당 패키지의 계측값이 없다.

## 시험과 합격 기준

최악 전원·클록 조건에서 유휴 전후 첫/마지막 데이터와 Valid를 대조하고 선택한 표의 한계 위반을 기록한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [need/power_up](V-hbf-power_up.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

# Measure the sideband at the receiver

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`V-UCIE-SBPHY` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

At 800 MT/s, check at least 200 ps of setup and hold around the falling edge. Exercise permitted requests while the main clock is stopped.

**Original review note** · Confirm the package load and I/O cell specifications.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-SBPHY)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [IP-UCIE-SBPHY](IP-UCIE-SBPHY.md) → V-UCIE-SBPHY

## Source and evidence

[UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13.1 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13.2 · PDF p.255](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.14 · PDF p.255](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Integration test · [Signal integrity](SS-SI.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · 사이드밴드 전기 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [UCIE-SBPHY](IP-UCIE-SBPHY.md) → V-UCIE-SBPHY

**신규 검증 · 차단**

패키지 부하·I/O 셀 사양이 필요하다.

## 시험과 합격 기준

800 MT/s SDR에서 수신 클록 하강 에지 기준 setup·hold 각각 최소 200 ps와 주 클록 정지 중 지원 명령 완료를 대조한다. 허용 범위 밖이면 기동하지 않는다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [need/sideband](V-hbf-sideband.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

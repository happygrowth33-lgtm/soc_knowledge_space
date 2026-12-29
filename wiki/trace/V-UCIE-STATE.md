# Keep outstanding requests safe during retraining

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-STATE` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Force retraining from either end during traffic. Complete each request once or report its failure. Reject stale responses after a new session starts.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-STATE)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-STATE](IP-UCIE-STATE.md) → V-UCIE-STATE

## Source and evidence

[UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.1 · PDF p.170](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.2 · PDF p.170](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.3 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.4 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.1 · PDF p.565](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.2 · PDF p.566](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.4 · PDF p.566](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.5 · PDF p.567](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.6 · PDF p.568](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.7 · PDF p.568](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.8 · PDF p.569](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.1 · PDF p.575](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.2 · PDF p.576](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)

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

# Hold the first request until the link is ready

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-GATE` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Delay each startup stage in turn. Check for early acceptance, missing responses and duplicate completions at the first transfer.

**Original review note** · The baseline still has an early request issue. Repeat that scenario after the startup fix.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-GATE)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-GATE](IP-UCIE-GATE.md) → V-UCIE-GATE

## Source and evidence

[UCIe 3.0 §3.2 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.8 · PDF p.553](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 29 December engineering test

**Partial** · Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold.

**Still open** · The bench queues demand before the link is up. It does not force ARVALID into an inactive slice. Test each training stage and independent transmitter timing.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## 설계 기록 · 링크 기동과 첫 거래 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-GATE](IP-UCIE-GATE.md) → V-UCIE-GATE

**신규 검증 · 차단**

기준선의 조기 요청 차단 항목이 남았다. 후속 기동 시험만으로 해제하지 않는다.

## 시험과 합격 기준

단계별 대기와 조기 요청을 삽입하고 준비 전 승인·무응답·중복 완료가 0건인지 추적한다.

## 기존 시험을 조사할 출발점

[ucie/1064](V-ucie-1064.md) · [need/power_up](V-hbf-power_up.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

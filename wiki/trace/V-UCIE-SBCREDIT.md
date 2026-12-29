# Keep sideband traffic moving

**Micro Architecture Planning** · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`V-UCIE-SBCREDIT` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exhaust credits, stall the partner and resume traffic. Check for missing replies, negative credits and a link that never recovers.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBCREDIT)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [IP-UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) → V-UCIE-SBCREDIT

## Source and evidence

[UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.1 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.2 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.3 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.4 · PDF p.302](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Sideband traffic](SS-SB.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted)

## 설계 기록 · 사이드밴드 진행·무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) → V-UCIE-SBCREDIT

**신규 검증 · 시험 예정**

타임아웃과 재전송 뒤 부수 효과를 추적한다.

## 시험과 합격 기준

크레딧 고갈·상대 정지·오류 응답 후 재개를 주입한다. 음수 크레딧·응답 누락·영구 대기가 없어야 한다.

## 기존 시험을 조사할 출발점

[need/sideband](V-hbf-sideband.md) · [ucie/1004](V-ucie-1004.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md)

[상태 해석](../method.md)

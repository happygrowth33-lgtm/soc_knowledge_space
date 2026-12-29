# Keep outstanding requests safe during retraining

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-STATE` · [Guide](../guide.md) · [Design status](../../index.html)

Force retraining from either end during traffic. Complete each request once or report its failure. Reject stale responses after a new session starts.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-STATE)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-STATE → [V-UCIE-STATE](V-UCIE-STATE.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.1 · PDF p.170](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.2 · PDF p.170](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.3 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7.4 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.1 · PDF p.565](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.2 · PDF p.566](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.4 · PDF p.566](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.5 · PDF p.567](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.6 · PDF p.568](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.7 · PDF p.568](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.8 · PDF p.569](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.1 · PDF p.575](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.2 · PDF p.576](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-REPLAY.md) and [Test planned](V-UCIE-STATE.md) for this requirement.

## 설계 기록 · 재훈련과 세션 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-STATE → [시험 예정](V-UCIE-STATE.md)

**신규 설계 조건 · 검토 초안**

재훈련 시 거래와 재전송 상태를 보존하고, 실제 링크 실패 시 정상 완료를 중지한 뒤 양단에 원인을 알린다.

## 근거와 적용 판본

[UCIe §3.5 · p.89–90](UCIe-3.md) · [UCIe §3.8 · p.93–94](UCIe-3.md) · [UCIe §4.5.3.7 · p.168–169](UCIe-4.md) · [UCIe §4.5.3.7.1 · p.170](UCIe-4.md) · [UCIe §4.5.3.7.2 · p.170](UCIe-4.md) · [UCIe §4.5.3.7.3 · p.171](UCIe-4.md) · [UCIe §4.5.3.7.4 · p.171](UCIe-4.md) · [UCIe §10.3.3 · p.564–565](UCIe-10.md) · [UCIe §10.3.3.1 · p.565](UCIe-10.md) · [UCIe §10.3.3.2 · p.566](UCIe-10.md) · [UCIe §10.3.3.4 · p.566–567](UCIe-10.md) · [UCIe §10.3.3.5 · p.567](UCIe-10.md) · [UCIe §10.3.3.6 · p.568](UCIe-10.md) · [UCIe §10.3.3.7 · p.568–569](UCIe-10.md) · [UCIe §10.3.3.8 · p.569–571](UCIe-10.md) · [UCIe §10.3.5.1 · p.575](UCIe-10.md) · [UCIe §10.3.5.2 · p.576](UCIe-10.md)

## 기존 설계와의 관계

[ucie/999](IP-ucie-999.md) · [ucie/971](IP-ucie-971.md)

검토할 코드 · [rtl/ucie/ucie_adapter_lsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_lsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NLINK](../fw/registers.md#nlink)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-STATE.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)

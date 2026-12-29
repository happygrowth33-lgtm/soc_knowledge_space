# Start the sideband before the main link

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`V-UCIE-SBINIT` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Delay or disconnect a partner during reset and sideband setup. The PHY must recover or report a training error within the allowed time.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBINIT)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-SBINIT](IP-UCIE-SBINIT.md) → V-UCIE-SBINIT

## Source and evidence

[UCIe 3.0 §4.0 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1 · PDF p.125](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3 · PDF p.131](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.1 · PDF p.132](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.2 · PDF p.133](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.8 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Integration test · [Link training](SS-TRAIN.md)

### Physical targets

[phy](PNR-phy.md) · External review

## 설계 기록 · 측대역 초기화와 기동 실패

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-SBINIT](IP-UCIE-SBINIT.md) → V-UCIE-SBINIT

**신규 검증 · 시험 예정**

디지털 상태기와 아날로그 훈련 응답 모델을 구분한다.

## 시험과 합격 기준

상대 기동 지연, 응답 유실과 영구 단절을 주입하고 제한 시간 안에 복구 또는 TRAINERROR를 확인한다.

## 기존 시험을 조사할 출발점

[ucie/1064](V-ucie-1064.md) · [need/phy](V-hbf-phy.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md)

[상태 해석](../method.md)

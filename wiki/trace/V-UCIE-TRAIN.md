# Agree on signal timing and link speed

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`V-UCIE-TRAIN` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise every training stage, including voltage, timing, deskew and speed selection. A failed stage must prevent the link from entering Active.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-TRAIN)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-TRAIN](IP-UCIE-TRAIN.md) → V-UCIE-TRAIN

## Source and evidence

[UCIe 3.0 §4.4 · PDF p.119](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.4.1 · PDF p.120](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.1 · PDF p.125](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.2 · PDF p.127](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.3 · PDF p.128](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.4 · PDF p.129](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4 · PDF p.155](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.1 · PDF p.156](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.2 · PDF p.157](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.3 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.4 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.5 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.6 · PDF p.159](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.7 · PDF p.160](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.8 · PDF p.161](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.9 · PDF p.161](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.10 · PDF p.162](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.11 · PDF p.164](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.12 · PDF p.164](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.13 · PDF p.167](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.5 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.6 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.25 · PDF p.496](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.26 · PDF p.497](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.27 · PDF p.497](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.28 · PDF p.498](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.29 · PDF p.498](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link training](SS-TRAIN.md)

### Physical targets

[phy](PNR-phy.md) · External review

## 설계 기록 · 훈련 시퀀스와 속도 확정

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-TRAIN](IP-UCIE-TRAIN.md) → V-UCIE-TRAIN

**신규 검증 · 시험 예정**

RTL의 AFE 응답은 전기적 여유의 증거가 아니다.

## 시험과 합격 기준

Tx·Rx 주도 점검 및 눈 폭 스윕, 각 훈련 단계의 성공·거부·시간 초과를 주입한다. 최종 속도 불일치 및 훈련 실패 상태에서 Active 진입이 0건이어야 한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [ucie/1064](V-ucie-1064.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md)

[상태 해석](../method.md)

# Put every byte back on the right lane

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`V-UCIE-LANE` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drive each lane separately and in bursts. Compare the recovered bytes and valid signal on both normal and reversed connections.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-LANE)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-LANE](IP-UCIE-LANE.md) → V-UCIE-LANE

## Source and evidence

[UCIe 3.0 §4.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.2 · PDF p.100](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.2 · PDF p.104](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.2.1 · PDF p.105](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.1 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Integration test · [Link training](SS-TRAIN.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · 바이트·레인·Valid 정렬

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-LANE](IP-UCIE-LANE.md) → V-UCIE-LANE

**신규 검증 · 시험 예정**

출력 패드와 수신 FIFO를 별도 관측한다.

## 시험과 합격 기준

각 바이트·레인의 단독 토글과 연속 플릿을 정상·반전 배선에 통과시킨다. 중복·순서 오류가 0건이어야 한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [ucie/1014](V-ucie-1014.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

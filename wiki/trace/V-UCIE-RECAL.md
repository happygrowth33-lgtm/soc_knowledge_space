# Keep traffic safe during recalibration

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`V-UCIE-RECAL` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Change temperature and voltage during a recalibration request. Check that the link resumes safely or reports a failure without replaying stale data.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-RECAL)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-RECAL](IP-UCIE-RECAL.md) → V-UCIE-RECAL

## Source and evidence

[UCIe 3.0 §4.6 · PDF p.173](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.8 · PDF p.171](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link training](SS-TRAIN.md)

### Physical targets

[phy](PNR-phy.md) · External review

## 설계 기록 · 운영 중 재보정과 오류 경로

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-RECAL](IP-UCIE-RECAL.md) → V-UCIE-RECAL

**신규 검증 · 조건부**

상대와 PHY의 재보정 채택 범위를 확인한다.

## 시험과 합격 기준

온도·전압 변화 중 재보정 요청과 거래를 교차한다. 이전 거래 누출, 조기 Active, 영구 정지가 없어야 한다.

## 기존 시험을 조사할 출발점

[ucie/999](V-ucie-999.md) · [ucie/971](V-ucie-971.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md)

[상태 해석](../method.md)

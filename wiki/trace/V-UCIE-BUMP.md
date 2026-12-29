# Match the x64 bump map at both ends

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`V-UCIE-BUMP` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the package connections for opens, shorts and alignment. Compare the extracted channel loss and crosstalk at 32 GT/s with Table 5-17.

**Original review note** · We need the package routes and their extracted electrical model.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-BUMP)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [IP-UCIE-BUMP](IP-UCIE-BUMP.md) → V-UCIE-BUMP

## Source and evidence

[UCIe 3.0 §5.0 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2 · PDF p.186](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2.1 · PDF p.186](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2.2 · PDF p.188](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7 · PDF p.205](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.1 · PDF p.208](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2 · PDF p.209](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.1 · PDF p.210](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.2 · PDF p.211](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.5 · PDF p.231](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Integration test · [Signal integrity](SS-SI.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · UCIe-A x64 패키지 연결

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [UCIE-BUMP](IP-UCIE-BUMP.md) → V-UCIE-BUMP

**신규 검증 · 차단**

패키지 기판 배선과 추출 모델이 필요하다.

## 시험과 합격 기준

양단 net-to-bump 대조와 배선 추출로 미접속·쇼트·오정렬 0건과 표 5-17을 확인한다. 32 GT/s에서 L(fN) > −5 dB, XT(fN) < min(1.5 L(fN) − 19, −24) dB를 모두 만족한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [need/outline](V-hbf-outline.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

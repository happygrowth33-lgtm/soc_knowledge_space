# Match the x64 bump map at both ends

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`IP-UCIE-BUMP` · [Guide](../guide.md) · [Design status](../../index.html)

Check the package connections for opens, shorts and alignment. Compare the extracted channel loss and crosstalk at 32 GT/s with Table 5-17.

**Original review note** · We need the package routes and their extracted electrical model.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-BUMP)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → IP-UCIE-BUMP → [V-UCIE-BUMP](V-UCIE-BUMP.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §5.0 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2 · PDF p.186](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2.1 · PDF p.186](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.2.2 · PDF p.188](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7 · PDF p.205](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.1 · PDF p.208](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2 · PDF p.209](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.1 · PDF p.210](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.2 · PDF p.211](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.5 · PDF p.231](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-SI.md) and [Blocked](V-UCIE-BUMP.md) for this requirement.

## 설계 기록 · UCIe-A x64 패키지 연결

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → UCIE-BUMP → [차단](V-UCIE-BUMP.md)

**신규 설계 조건 · 검토 초안**

32 GT/s x64 모듈의 방향별 데이터·Valid·Clock·예비·측대역 범프와 전원 기준을 패키지 넷리스트에 대응시킨다.

## 근거와 적용 판본

[UCIe §5.0 · p.184](UCIe-5.md) · [UCIe §5.1 · p.184](UCIe-5.md) · [UCIe §5.2 · p.186](UCIe-5.md) · [UCIe §5.2.1 · p.186–187](UCIe-5.md) · [UCIe §5.2.2 · p.188–190](UCIe-5.md) · [UCIe §5.7 · p.205–208](UCIe-5.md) · [UCIe §5.7.1 · p.208–209](UCIe-5.md) · [UCIe §5.7.2 · p.209–210](UCIe-5.md) · [UCIe §5.7.2.1 · p.210–211](UCIe-5.md) · [UCIe §5.7.2.2 · p.211–218](UCIe-5.md) · [UCIe §5.7.2.5 · p.231–234](UCIe-5.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [need/outline](IP-hbf-outline.md)

검토할 코드 · [rtl/ucie/ucie_logphy.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-BUMP.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)

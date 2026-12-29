# Verify the physical 64-lane link

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-hbf-phy` · [Guide](../guide.md) · [Design status](../../index.html)

Check the UCIe-A interface on a physical link, including training, lane repair, signaling and electrical limits.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/phy)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-hbf-phy → [V-hbf-phy](V-hbf-phy.md)

Physical design · [phy](PNR-phy.md)

## Source and acceptance

[hbf_requirements.toml L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L58) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.79](../../raw/hbf.pdf#page=79) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.81](../../raw/hbf.pdf#page=81) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84)

Review the [subsystem test](SS-ADAPTER.md) and [Deferred](V-hbf-phy.md) for this requirement.

## 설계 기록 · 64레인 UCIe PHY

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `need/phy` → [검증 deferred](V-hbf-phy.md)

## 판정할 조건

x64 레인의 훈련, 레인 정렬 및 SG3 32 GT/s를 지정 전압·온도·채널에서 독립 계측하고 전기 규격을 모두 충족한다.

## 출처

ontology/hbf_requirements.toml:58

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 16, 18, 19, 20, 21, 79, 80, 81, 84

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`deferred` · 프로젝트가 물리 계층을 보류했다. 논리 PHY 파일은 존재하며 전기 특성과 실물 PHY는 미확인이다.

- [rtl/ucie/ucie_logphy.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_logphy.sv#L1)

## 추적

[시험·증거·보류 사유](V-hbf-phy.md) → [phy · 별도 판정](PNR-phy.md)

## 관련 신규 조건

[UCIE-RDI](IP-UCIE-RDI.md) · [UCIE-LANE](IP-UCIE-LANE.md) · [UCIE-SBINIT](IP-UCIE-SBINIT.md) · [UCIE-REPAIR](IP-UCIE-REPAIR.md) · [UCIE-TRAIN](IP-UCIE-TRAIN.md) · [UCIE-BUMP](IP-UCIE-BUMP.md) · [UCIE-TXRX](IP-UCIE-TXRX.md) · [UCIE-CLOCK](IP-UCIE-CLOCK.md) · [UCIE-SBPHY](IP-UCIE-SBPHY.md) · [UCIE-BER](IP-UCIE-BER.md) · [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) · [UCIE-SCOPE](IP-UCIE-SCOPE.md)

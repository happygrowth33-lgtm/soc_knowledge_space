# Verify the physical 64-lane link

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`V-hbf-phy` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the UCIe-A interface on a physical link, including training, lane repair, signaling and electrical limits.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/phy)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-hbf-phy](IP-hbf-phy.md) → V-hbf-phy

## Source and evidence

[hbf_requirements.toml L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L58) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.79](../../raw/hbf.pdf#page=79) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.81](../../raw/hbf.pdf#page=81) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[phy](PNR-phy.md) · Separate scope

## 설계 기록 · 64레인 UCIe PHY

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [need/phy](IP-hbf-phy.md) → V-hbf-phy

**검증 기준선 · deferred**

미채택 옵션 · 프로젝트가 물리 계층을 보류했다. 논리 PHY 파일은 존재하며 전기 특성과 실물 PHY는 미확인이다.

x64 레인의 훈련, 레인 정렬 및 SG3 32 GT/s를 지정 전압·온도·채널에서 독립 계측하고 전기 규격을 모두 충족한다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[phy · 별도 판정](PNR-phy.md)

# Read the link capabilities

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`V-ucie-1012` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the link’s advertised capabilities with the configuration that firmware discovers and the mode the endpoints select.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/1012)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-1012](IP-ucie-1012.md) → V-ucie-1012

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · Link Capability 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/1012](IP-ucie-1012.md) → V-ucie-1012

**검증 기준선 · gap**

구현 미확인 · 협상 비트 상수는 있다. Link Capability 레지스터에서 호스트가 읽는 경로는 미확인이다.

링크 구성 레지스터의 Format 6 지원 비트를 실제 호스트 경로로 읽어 광고값과 일치시킨다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

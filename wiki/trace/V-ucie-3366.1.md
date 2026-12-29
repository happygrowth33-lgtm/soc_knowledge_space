# Exchange the first HBF Sync message

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`V-ucie-3366.1` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

After profile negotiation, verify that both ends send and recognize Sync before normal traffic starts.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.1)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-3366.1](IP-ucie-3366.1.md) → V-ucie-3366.1

## Source and evidence

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope

## 설계 기록 · Sync 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/3366.1](IP-ucie-3366.1.md) → V-ucie-3366.1

**검증 기준선 · gap**

기능 미구현 · Basic Profile 이외의 상대에서는 준비가 차단된다.

HBF Profile 독립 상대와 협상하고 첫 Sync 메시지의 인코딩, 수신 처리, 누락 시 동작을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

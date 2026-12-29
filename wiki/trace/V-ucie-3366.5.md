# Agree on how to signal a link error

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`V-ucie-3366.5` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Confirm the HBF error encoding with an independent partner before assigning any reserved value.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.5)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-3366.5](IP-ucie-3366.5.md) → V-ucie-3366.5

## Source and evidence

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope

## 설계 기록 · Error 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/3366.5](IP-ucie-3366.5.md) → V-ucie-3366.5

**검증 기준선 · gap**

기능 미구현 · 내부 link_error 신호만으로 상대방의 HBF Error 메시지 수신을 충족할 수 없다.

규격의 프로토콜 오류를 주입하고 상대방이 Error 메시지를 정확하게 해석하여 규정된 후속 조치를 수행해야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

# Keep all eight SYNC bits intact

**Micro Architecture Planning** · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`V-ucie-3366.2` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Toggle each bit across message boundaries and compare the reconstructed value at the receiver.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3366.2)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-3366.2](IP-ucie-3366.2.md) → V-ucie-3366.2

## Source and evidence

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 8비트 SYNC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/3366.2](IP-ucie-3366.2.md) → V-ucie-3366.2

**검증 기준선 · gap**

기능 미구현 · 표준 HBF 8비트 SYNC 필드를 내보내는 메시지 경로가 확인되지 않았다.

AoU 0.8 부록 D에서 요구하는 거래에 8비트 SYNC가 지정 위치와 값으로 들어가고 예외 거래에는 없어야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md)

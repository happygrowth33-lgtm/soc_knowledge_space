# Start the HBF profile with a Sync message

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-AOU` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check profile ID 1, revision 0 and options 0 before exchanging Sync. The current link selects Basic Profile 0, so an independent HBF exchange is still pending.

**Original review note** · The current link selects the Basic Profile. The HBF profile in Appendix D is still under development.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AOU)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-AOU](IP-UCIE-AOU.md) → V-UCIE-AOU

## Source and evidence

[UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) · [AoU 0.8 p.67](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=67)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 설계 기록 · AoU HBF Profile 선택과 Sync

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-AOU](IP-UCIE-AOU.md) → V-UCIE-AOU

**신규 검증 · 차단**

현재 hbf_link_cfg는 Basic Profile을 선택한다. AoU 부록 D는 개발 중이다.

## 시험과 합격 기준

ID·Rev·Opt를 각각 불일치시키고 초기 Sync를 누락·중복·지연한다. 정상 합의 뒤에만 AXI를 통과시킨다.

## 기존 시험을 조사할 출발점

[ucie/3366.1](V-ucie-3366.1.md) · [ucie/995](V-ucie-995.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

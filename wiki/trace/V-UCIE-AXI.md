# Preserve AXI identifiers and credits

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-AXI` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise the 8 SYNC bits, 9 USER bits and 14 ID bits where the HBF profile uses them. Check for lost data, duplicate responses and credit overruns.

**Original review note** · We need an HBF encoder and decoder plus a partner built by an independent team.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AXI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-AXI](IP-UCIE-AXI.md) → V-UCIE-AXI

## Source and evidence

[UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.62](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=62) · [AoU 0.8 p.67](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=67) · [AoU 0.8 p.75](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=75)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 설계 기록 · 다중 포트 AXI 식별과 크레딧

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-AXI](IP-UCIE-AXI.md) → V-UCIE-AXI

**신규 검증 · 차단**

HBF 프로파일 인코더·디코더와 독립 상대 검증이 필요하다.

## 시험과 합격 기준

각 비트 단독 전환, 같은 ID의 다른 포트, 폭 변환, 읽기·쓰기 동시 역압과 크레딧 0을 섞어 손실·중복·음수 크레딧 0건을 확인한다.

## 기존 시험을 조사할 출발점

[ucie/1314](V-ucie-1314.md) · [ucie/3357](V-ucie-3357.md) · [ucie/3360](V-ucie-3360.md) · [ucie/3366.2](V-ucie-3366.2.md) · [ucie/3366.3](V-ucie-3366.3.md) · [ucie/3366.4](V-ucie-3366.4.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

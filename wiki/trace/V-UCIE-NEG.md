# Agree on Streaming Format 6

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-NEG` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Both partners must select the same 256-byte format with optional bytes. Do not start traffic when the partners cannot agree.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-NEG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-NEG](IP-UCIE-NEG.md) → V-UCIE-NEG

## Source and evidence

[UCIe 3.0 §2.0 · PDF p.51](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.0 · PDF p.58](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.1 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.4 · PDF p.85](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 설계 기록 · Streaming과 Format 6의 양단 협상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-NEG](IP-UCIE-NEG.md) → V-UCIE-NEG

**신규 검증 · 시험 예정**

기존 내부 협상 시험을 외부 상대에 확대한다.

## 시험과 합격 기준

정상·일방 미지원·광고 순서 반전·무응답·중복 응답을 시험하고 양단 최종 형식과 실패 사유를 대조한다.

## 기존 시험을 조사할 출발점

[ucie/995](V-ucie-995.md) · [ucie/1004](V-ucie-1004.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

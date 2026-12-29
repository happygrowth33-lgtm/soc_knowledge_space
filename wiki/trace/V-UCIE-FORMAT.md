# Keep every byte in its assigned position

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-FORMAT` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check all 256 byte positions in both directions. Two header bytes and four CRC bytes leave 250 bytes for the protocol, including its own control information.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-FORMAT)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-FORMAT](IP-UCIE-FORMAT.md) → V-UCIE-FORMAT

## Source and evidence

[UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3 · PDF p.71](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.5 · PDF p.84](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.1 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 설계 기록 · Format 6 바이트 소유권

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-FORMAT](IP-UCIE-FORMAT.md) → V-UCIE-FORMAT

**신규 검증 · 시험 예정**

250 B에는 프로토콜 정보도 들어 있다.

## 시험과 합격 기준

0~255 위치를 하나씩 바꾸고 양방향 바이트 지도를 대조한다. 예약 비트·선택 바이트와 실제 AXI 유효량을 따로 센다.

## 기존 시험을 조사할 출발점

[ucie/1014](V-ucie-1014.md) · [ucie/3360](V-ucie-3360.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

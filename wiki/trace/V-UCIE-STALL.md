# Pause transfers at a clean boundary

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`V-UCIE-STALL` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the stall handshake on FDI and RDI for each transition. Keep valid and ready-to-send signals low while the upper layer acknowledges the stall.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-STALL)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [IP-UCIE-STALL](IP-UCIE-STALL.md) → V-UCIE-STALL

## Source and evidence

[UCIe 3.0 §10.3 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5 · PDF p.575](https://www.uciexpress.org/3-0-spec-download)

Integration test · [FDI and RDI](SS-IFACE.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)

## 설계 기록 · Stall 요청·승인과 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [UCIE-STALL](IP-UCIE-STALL.md) → V-UCIE-STALL

**신규 검증 · 시험 예정**

FDI와 RDI의 사용 조건을 별도로 작성한다.

## 시험과 합격 기준

요청·승인 상승/하강 순서, clean boundary와 리셋 교차를 assertion으로 검사한다. 조합 경로를 배선 후에도 확인한다.

## 기존 시험을 조사할 출발점

[ucie/999](V-ucie-999.md) · [ucie/999_3](V-ucie-999_3.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md)

[상태 해석](../method.md)

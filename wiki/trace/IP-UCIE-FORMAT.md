# Keep every byte in its assigned position

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-FORMAT` · [Guide](../guide.md) · [Design status](../../index.html)

Check all 256 byte positions in both directions. Two header bytes and four CRC bytes leave 250 bytes for the protocol, including its own control information.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-FORMAT)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-FORMAT → [V-UCIE-FORMAT](V-UCIE-FORMAT.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3 · PDF p.71](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.5 · PDF p.84](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.1 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-STREAM.md) and [Test planned](V-UCIE-FORMAT.md) for this requirement.

## 설계 기록 · Format 6 바이트 소유권

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-FORMAT → [시험 예정](V-UCIE-FORMAT.md)

**신규 설계 조건 · 검토 초안**

FDI 256 B를 두 128 B 구간으로 대조한다. 어댑터 헤더 2 B와 구간별 CRC 2 B씩을 제외한 250 B의 프로토콜 영역을 보존한다.

## 근거와 적용 판본

[UCIe §2.4.4 · p.57](UCIe-2.md) · [UCIe §3.3 · p.71](UCIe-3.md) · [UCIe §3.3.4 · p.80–84](UCIe-3.md) · [UCIe §3.3.5 · p.84–85](UCIe-3.md) · [UCIe §10.3.1 · p.559–562](UCIe-10.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1014](IP-ucie-1014.md) · [ucie/3360](IP-ucie-3360.md)

검토할 코드 · [rtl/link/hbf_link_tx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_tx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-FORMAT.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

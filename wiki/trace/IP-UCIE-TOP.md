# Keep one link independent of the next

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-TOP` · [Guide](../guide.md) · [Design status](../../index.html)

Assign one x64 module and one FDI/RDI pair to each HBF channel. Reset any one of the 16 channels and check the other 15 keep working.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-TOP)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-TOP → [V-UCIE-TOP](V-UCIE-TOP.md)

Physical design · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · [system](PNR-system.md)

## Source and acceptance

[UCIe 3.0 §1.0 · PDF p.38](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.2 · PDF p.43](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.3 · PDF p.43](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.4 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2.1 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.4 · PDF p.49](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.5 · PDF p.50](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.0 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-STREAM.md) and [Test planned](V-UCIE-TOP.md) for this requirement.

## 설계 기록 · 단일 모듈과 채널 독립성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-TOP → [시험 예정](V-UCIE-TOP.md)

**신규 설계 조건 · 검토 초안**

HBF 채널마다 x64 모듈 하나와 FDI·RDI 한 쌍을 배정한다. 다른 채널 기동이나 실패에 의존하지 않는다.

## 근거와 적용 판본

[UCIe §1.0 · p.38–41](UCIe-1.md) · [UCIe §1.1 · p.42](UCIe-1.md) · [UCIe §1.1.1 · p.42](UCIe-1.md) · [UCIe §1.1.2 · p.43](UCIe-1.md) · [UCIe §1.1.3 · p.43–44](UCIe-1.md) · [UCIe §1.1.4 · p.44](UCIe-1.md) · [UCIe §1.2 · p.44](UCIe-1.md) · [UCIe §1.2.1 · p.44–45](UCIe-1.md) · [UCIe §1.4 · p.49](UCIe-1.md) · [UCIe §1.5 · p.50](UCIe-1.md) · [UCIe §10.0 · p.521](UCIe-10.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/channels](IP-hbf-channels.md) · [ucie/1064](IP-ucie-1064.md)

검토할 코드 · [rtl/link/hbf_link_cfg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_cfg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [BUCCAP](../fw/registers.md#buccap)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-TOP.md) → [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md)

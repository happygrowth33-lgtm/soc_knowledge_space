# Match each sideband reply to its request

**Micro Architecture Planning** · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`IP-UCIE-SBREG` · [Guide](../guide.md) · [Design status](../../index.html)

Check addresses, access width and response codes. At offset 0x8004, wait for busy to clear before sending another request through 0x8010.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBREG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → IP-UCIE-SBREG → [V-UCIE-SBREG](V-UCIE-SBREG.md)

Physical design · [hbf_sbreg](PNR-hbf_sbreg.md) · [hbf_sbreg_host](PNR-hbf_sbreg_host.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §7.1.1 · PDF p.269](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-SB.md) and [Test planned](V-UCIE-SBREG.md) for this requirement.

## 설계 기록 · 사이드밴드 레지스터 요청

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → UCIE-SBREG → [시험 예정](V-UCIE-SBREG.md)

**신규 설계 조건 · 검토 초안**

주소 공간, 32·64비트 폭과 읽기·쓰기를 보존한다. 응답 상태와 요청을 대응시키고 busy 중 두 번째 요청을 발행하지 않는다.

## 근거와 적용 판본

[UCIe §7.1.1 · p.269–271](UCIe-7.md) · [UCIe §7.1.2.1 · p.272–274](UCIe-7.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/sideband](IP-hbf-sideband.md) · [need/mmio](IP-hbf-mmio.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SBREG.md) → [hbf_sbreg · not_run](PNR-hbf_sbreg.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

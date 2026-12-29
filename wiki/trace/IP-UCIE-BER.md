# Measure the raw link error rate

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`IP-UCIE-BER` · [Guide](../guide.md) · [Design status](../../index.html)

Use the 10⁻¹⁵ limit for the 32 GT/s advanced package. Report bits tested, errors and confidence. Keep negotiated retry active until the next link initialization.

**Original review note** · Fault injection exercises recovery. We still need enough measured bits to bound the raw error rate.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-BER)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → IP-UCIE-BER → [V-UCIE-BER](V-UCIE-BER.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-SI.md) and [Blocked](V-UCIE-BER.md) for this requirement.

## 설계 기록 · BER 경계와 재전송 능력

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → UCIE-BER → [차단](V-UCIE-BER.md)

**신규 설계 조건 · 검토 초안**

UCIe-A 32 GT/s에서 표 5-32 원시 BER 한계 10⁻¹⁵를 적용한다. Format 6에서 Retry를 지원하고 합의 후 다음 링크 초기화 전까지 유지한다. 보호 능력이 없는 속도를 광고하지 않는다.

## 근거와 적용 판본

[UCIe §3.8 · p.93–94](UCIe-3.md) · [UCIe §5.10 · p.250–251](UCIe-5.md) · [UCIe §3.2.1.2 · p.63–70](UCIe-3.md)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [ucie/999_2](IP-ucie-999_2.md)

검토할 코드 · [rtl/ucie/ucie_logphy.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NERR](../fw/registers.md#nerr)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-BER.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)

# Count link errors on the right channel

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`IP-hbf-admin_ucie` · [Guide](../guide.md) · [Design status](../../index.html)

Inject flit errors, retries and retraining. Compare the hardware counters with the events observed on each channel.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_ucie)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-admin_ucie → [V-hbf-admin_ucie](V-hbf-admin_ucie.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[hbf_requirements.toml L223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L223) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43)

Review the [subsystem test](SS-MGMT.md) and [Needs evidence](V-hbf-admin_ucie.md) for this requirement.

## 설계 기록 · UCIe 오류 카운터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/admin_ucie` → [검증 gap](V-hbf-admin_ucie.md)

## 판정할 조건

실제 링크에서 발생시킨 플릿·CRC 오류·재전송·재훈련 수와 채널별 관리 명령의 값을 정확히 일치시킨다.

## 출처

ontology/hbf_requirements.toml:223

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43

## 구현 기준선

`partial` · 링크 이벤트와 관리 명령이 있으나 실제 링크 카운터가 끝까지 연결됐는지 입증되지 않았다.

- [rtl/hbf/hbf_csr.sv L383](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L383)
- [rtl/ucie/ucie_adapter_tx.sv L133](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L133)

## 추적

[시험·증거·보류 사유](V-hbf-admin_ucie.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## FW 레지스터

[LOGKIND](../fw/registers.md#logkind) · [NERR](../fw/registers.md#nerr) · [NLINK](../fw/registers.md#nlink) · [NSNAP](../fw/registers.md#nsnap) · [NLOST](../fw/registers.md#nlost) · [TIME](../fw/registers.md#time)

## 관련 신규 조건

[UCIE-PARITY](IP-UCIE-PARITY.md) · [UCIE-LOG](IP-UCIE-LOG.md)

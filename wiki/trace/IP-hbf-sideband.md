# Read and write registers over the sideband

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`IP-hbf-sideband` · [Guide](../guide.md) · [Design status](../../index.html)

Check the channel and address of every request. Return errors and completions in the right order and identify which side owns each mailbox.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/sideband)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-sideband → [V-hbf-sideband](V-hbf-sideband.md)

Physical design · [hbf_sbreg](PNR-hbf_sbreg.md) · [hbf_sbreg_host](PNR-hbf_sbreg_host.md)

## Source and acceptance

[hbf_requirements.toml L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L253) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.63](../../raw/hbf.pdf#page=63) · [HBF 0.7.0 p.64](../../raw/hbf.pdf#page=64)

Review the [subsystem test](SS-MGMT.md) and [Needs evidence](V-hbf-sideband.md) for this requirement.

## 설계 기록 · UCIe 사이드밴드 레지스터 접근

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/sideband` → [검증 gap](V-hbf-sideband.md)

## 판정할 조건

채널과 주소별 읽기·쓰기, 오류 응답과 응답 순서를 확인한다. 호스트 우편함의 귀속을 확정하고 대상별 시험을 수행한다.

## 출처

ontology/hbf_requirements.toml:253

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 20, 63, 64

## 구현 기준선

`partial` · 사이드밴드 주소와 응답을 처리한다. 호스트 측 우편함 기능의 책임 범위가 남아 있다.

- [rtl/hbf/hbf_sbreg.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L113)
- [rtl/hbf/hbf_sbreg.sv L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L259)

## 추적

[시험·증거·보류 사유](V-hbf-sideband.md) → [hbf_sbreg · accepted](PNR-hbf_sbreg.md) / [hbf_sbreg_host · accepted](PNR-hbf_sbreg_host.md)

## 관련 신규 조건

[UCIE-SBREG](IP-UCIE-SBREG.md) · [UCIE-SBMSG](IP-UCIE-SBMSG.md) · [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) · [UCIE-SBPHY](IP-UCIE-SBPHY.md) · [UCIE-CSR](IP-UCIE-CSR.md) · [UCIE-MGMT](IP-UCIE-MGMT.md)

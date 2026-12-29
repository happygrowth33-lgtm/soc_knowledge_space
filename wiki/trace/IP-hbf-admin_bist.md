# Run a built-in memory test

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md) · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`IP-hbf-admin_bist` · [Guide](../guide.md) · [Design status](../../index.html)

Check pattern writes, scanning, fault detection and reporting against the vendor test plan. Record the decision if the feature is omitted.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/admin_bist)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-hbf-admin_bist → [V-hbf-admin_bist](V-hbf-admin_bist.md)

Physical design · [optional](PNR-optional.md)

## Source and acceptance

[hbf_requirements.toml L216](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L216) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47) · [HBF 0.7.0 p.48](../../raw/hbf.pdf#page=48) · [HBF 0.7.0 p.104](../../raw/hbf.pdf#page=104) · [HBF 0.7.0 p.105](../../raw/hbf.pdf#page=105)

Review the [subsystem test](SS-TEST.md) and [Deferred](V-hbf-admin_bist.md) for this requirement.

## 설계 기록 · 내장 자가 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `need/admin_bist` → [검증 deferred](V-hbf-admin_bist.md)

## 판정할 조건

지원 형식의 패턴 쓰기·스캔·결함 검출과 결과 보고를 제조사 기준으로 확인한다. 미채택 시 공식 범위 제외를 기록한다.

## 출처

ontology/hbf_requirements.toml:216

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 47, 48, 104, 105

## 구현 기준선

`deferred` · 0x07 명령을 미지원으로 거부한다. 명령 거부 시험은 BIST 수행을 검증하지 않는다.

- [rtl/hbf/hbf_csr.sv L375](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L375)

## 추적

[시험·증거·보류 사유](V-hbf-admin_bist.md) → [optional · 별도 판정](PNR-optional.md)

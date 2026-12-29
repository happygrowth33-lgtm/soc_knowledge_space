# Detect and repair failed vertical connections

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-hbf-tsv` · [Guide](../guide.md) · [Design status](../../index.html)

Find open or shorted connections, switch both ends to the assigned spare and report any fault that cannot be repaired.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/tsv)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-hbf-tsv → [V-hbf-tsv](V-hbf-tsv.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_requirements.toml L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L190) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15)

Review the [subsystem test](SS-REPAIR.md) and [Deferred](V-hbf-tsv.md) for this requirement.

## 설계 기록 · 불량 수직 연결 검출과 예비선 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `need/tsv` → [검증 deferred](V-hbf-tsv.md)

## 판정할 조건

제조사 지도에 따라 단선과 중복 불량을 주입하고 예비선 재배치, 상태 기록과 복구 불가 보고를 확인한다.

## 출처

ontology/hbf_requirements.toml:190

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15

## 구현 기준선

`deferred` · 제조사의 수직 연결 지도와 시험 구조가 없어 범위에서 제외됐다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-hbf-tsv.md) → [missing · 별도 판정](PNR-missing.md)

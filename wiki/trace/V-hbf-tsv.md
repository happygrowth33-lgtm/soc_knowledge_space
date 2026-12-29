# Detect and repair failed vertical connections

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-hbf-tsv` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Find open or shorted connections, switch both ends to the assigned spare and report any fault that cannot be repaired.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/tsv)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-hbf-tsv](IP-hbf-tsv.md) → V-hbf-tsv

## Source and evidence

[hbf_requirements.toml L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L190) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 불량 수직 연결 검출과 예비선 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [need/tsv](IP-hbf-tsv.md) → V-hbf-tsv

**검증 기준선 · deferred**

미채택 옵션 · 제조사의 수직 연결 지도와 시험 구조가 없어 범위에서 제외됐다.

제조사 지도에 따라 단선과 중복 불량을 주입하고 예비선 재배치, 상태 기록과 복구 불가 보고를 확인한다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

# Match each broken wire to a spare

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T10` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the repair table assigns no spare twice and reports unmapped faults.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T10)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T10 → [V-tsv-T10](V-tsv-T10.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T10.md) for this requirement.

## 설계 기록 · 불량선과 예비선의 대응표

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T10` → [검증 gap](V-tsv-T10.md)

## 판정할 조건

수리 가능 불량은 정상 예비 경로로 우회하며 활성 신호 간 중복 매핑과 누락이 없어야 한다.

## 출처

HBF07.p015.b15.s01 · HBF07.p019.b12.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 19

## 구현 기준선

`absent` · 활성 신호 경로만 존재한다. 예비선 선택기와 매핑 표는 미구현이다.

- [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102)

## 추적

[시험·증거·보류 사유](V-tsv-T10.md) → [missing · 별도 판정](PNR-missing.md)

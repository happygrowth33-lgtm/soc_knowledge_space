# Keep diagnostic results consistent

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md) · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md) · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T22` · [Guide](../guide.md) · [Design status](../../index.html)

Repeat the same fault at boot, through a management command and through self-repair. Compare the reported locations.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T22)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T22 → [V-tsv-T22](V-tsv-T22.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L24)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T22.md) for this requirement.

## 설계 기록 · 기동·ADMIN·자가수리의 공통 진단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T22` → [검증 gap](V-tsv-T22.md)

## 판정할 조건

기동, BIST type 1과 SELF_REP가 같은 결함표에 대해 모순 없는 결과를 내며 동시에 두 엔진이 구동되지 않는다.

## 출처

HBF_TEST.L30.6 · HBF_TEST.L24.1

## 구현 기준선

`absent` · ADMIN 거절 시험은 TSV 진단 실행을 증명하지 않는다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T22.md) → [missing · 별도 판정](PNR-missing.md)

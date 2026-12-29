# Keep diagnostics available after a control fault

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T08` · [Guide](../guide.md) · [Design status](../../index.html)

Break a diagnostic control wire and confirm that the redundant path still works.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T08)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T08 → [V-tsv-T08](V-tsv-T08.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T08.md) for this requirement.

## 설계 기록 · 진단 제어선 이중화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T08` → [검증 gap](V-tsv-T08.md)

## 판정할 조건

복제한 테스트 모드 제어선 중 한 선이 고장 나도 진단을 시작하거나 안전하게 오류 종료해야 한다.

## 출처

HBF_TEST.L30.4

## 구현 기준선

`absent` · 테스트 모드 제어선과 상호 점검 로직이 없다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T08.md) → [missing · 별도 판정](PNR-missing.md)

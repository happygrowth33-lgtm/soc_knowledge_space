# Keep diagnostics available after a control fault

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`V-tsv-T08` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Break a diagnostic control wire and confirm that the redundant path still works.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T08)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T08](IP-tsv-T08.md) → V-tsv-T08

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 진단 제어선 이중화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T08](IP-tsv-T08.md) → V-tsv-T08

**검증 기준선 · gap**

테스트 모드 제어선과 상호 점검 로직이 없다.

각 사본을 고정하고 모드 진입·복귀 및 결과 오류를 관찰한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

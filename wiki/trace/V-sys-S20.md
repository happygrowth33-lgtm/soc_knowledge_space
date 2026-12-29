# Run a read-only health check

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`V-sys-S20` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Confirm that a diagnostic read reports faults without changing stored data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S20)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S20](IP-sys-S20.md) → V-sys-S20

## Source and evidence

[hbf_test.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L28)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 비파괴 읽기 상태 검사

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S20](IP-sys-S20.md) → V-sys-S20

**검증 기준선 · gap**

기존 개별 ECC 시험과 제품 진단 기능을 구분했다.

오류 단계별 분포를 심고 독립 통계와 원본 데이터를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

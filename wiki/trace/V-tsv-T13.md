# Stop safely when a group runs out of spares

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T13` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Inject multiple faults into one repair group and check that the device reports the failure before using the damaged path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T13)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T13](IP-tsv-T13.md) → V-tsv-T13

## Source and evidence

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 그룹 내 복수 불량 시 안전 정지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T13](IP-tsv-T13.md) → V-tsv-T13

**검증 기준선 · gap**

일반적인 fatal 신호만으로 TSV 복구 불가 처리를 인정하지 않는다.

동일 그룹의 모든 두 결함 조합을 주입하고 다른 정상 채널의 진행과 차단 상태를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

# Evaluate one spare for every 32 signals

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T11` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Test every single failure in each proposed group and record the cost of the extra wires.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T11)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T11](IP-tsv-T11.md) → V-tsv-T11

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 32개 신호당 예비선 한 개 배정

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T11](IP-tsv-T11.md) → V-tsv-T11

**검증 기준선 · gap**

내부 제안이며 OCP에서 정한 선 개수가 아니다. 실제 본딩 맵은 미확정이다.

공급사 좌표표와 양단 넷리스트로 그룹 크기, 마지막 그룹, 예비선 수 및 독립성을 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

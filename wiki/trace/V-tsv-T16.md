# Read the repair map even when a path has failed

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T16` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check that the device can reach the map before it has applied the repairs described in that map.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T16)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T16](IP-tsv-T16.md) → V-tsv-T16

## Source and evidence

[hbf_boot.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L5) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 복구 표 자체의 부팅 의존성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T16](IP-tsv-T16.md) → V-tsv-T16

**검증 기준선 · gap**

NAND에서 표를 읽기 전에 선 복구가 필요한 순환 의존성을 해소해야 한다.

복구 표가 놓인 경로를 먼저 끊고 독립 부트 경로나 재진단으로 유한 시간 내 종료하는지 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

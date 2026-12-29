# Load the repair map before normal traffic

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T15` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Power up with a known repair map and verify the first command uses the repaired lanes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T15)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T15](IP-tsv-T15.md) → V-tsv-T15

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 전원 인가 시 복구 표 선적용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T15](IP-tsv-T15.md) → V-tsv-T15

**검증 기준선 · gap**

NAND 표와 분리된 초기 매핑 로드 경로가 필요하다.

일부 불량 채널의 첫 핀 명령과 매핑 유효 시각을 기록하고 잘못된 사본을 주입한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

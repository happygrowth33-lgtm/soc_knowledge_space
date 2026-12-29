# Keep late responses away from reused IDs

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`V-sys-S32` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Delay an old response until its ID is reused. The new transaction must never receive that response.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S32)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S32](IP-sys-S32.md) → V-sys-S32

## Source and evidence

[soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 늦은 응답과 재사용 ID 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S32](IP-sys-S32.md) → V-sys-S32

**검증 기준선 · gap**

두 CPU에서 메시 지연과 리셋을 겹친 종단 시험이 필요하다.

기한 직전·직후와 ID 순환 시점에서 응답을 지연시키고 잘못된 값·무통보 오류·영구 대기를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

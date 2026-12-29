# Keep late responses away from reused IDs

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`IP-sys-S32` · [Guide](../guide.md) · [Design status](../../index.html)

Delay an old response until its ID is reused. The new transaction must never receive that response.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S32)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S32 → [V-sys-S32](V-sys-S32.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S32.md) for this requirement.

## 설계 기록 · 늦은 응답과 재사용 ID 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S32` → [검증 gap](V-sys-S32.md)

## 판정할 조건

타임아웃 뒤 도착한 응답이 다음 CPU 읽기의 응답으로 소비되지 않아야 한다.

## 출처

docs/design/soc.md:270 · docs/design/soc.md:290

## 구현 기준선

`partial` · 두 CPU에서 메시 지연과 리셋을 겹친 종단 시험이 필요하다.

- [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

## 추적

[시험·증거·보류 사유](V-sys-S32.md) → [system · 별도 판정](PNR-system.md)

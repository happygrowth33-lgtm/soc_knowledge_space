# Reuse group numbers only after a step ends

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md)

`IP-sys-S33` · [Guide](../guide.md) · [Design status](../../index.html)

Hold a response across a step boundary and check that it cannot complete work for the next group.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S33)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S33 → [V-sys-S33](V-sys-S33.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L284](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L284)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S33.md) for this requirement.

## 설계 기록 · 스텝 경계의 그룹 번호 재사용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S33` → [검증 gap](V-sys-S33.md)

## 판정할 조건

이전 스텝의 그룹 읽기 반환과 다음 스텝에서 재사용한 번호의 데이터가 섞이지 않아야 한다.

## 출처

docs/design/soc.md:270 · docs/design/soc.md:284

## 구현 기준선

`partial` · 테이블 단위 축소 시험이 있다. RTL 스텝 경계와 전체 모델 형상은 미검증이다.

- [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

## 추적

[시험·증거·보류 사유](V-sys-S33.md) → [system · 별도 판정](PNR-system.md)

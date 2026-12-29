# Check every clock and reset crossing

**Micro Architecture Planning** · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`IP-sys-S37` · [Guide](../guide.md) · [Design status](../../index.html)

Review each crossing and exercise reset release at different clock phases.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S37)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S37 → [V-sys-S37](V-sys-S37.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290) · [hbf_test.md L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L20)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S37.md) for this requirement.

## 설계 기록 · 클록·리셋 도메인 경계 전수 점검

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S37` → [검증 gap](V-sys-S37.md)

## 판정할 조건

모든 비동기 경계의 데이터 일관성·리셋 해제·재수렴에 대해 미검토 위반이 없어야 한다.

## 출처

docs/design/soc.md:290 · HBF_TEST.L20.2

## 구현 기준선

`partial` · 동기화 모듈과 최종 배치의 전수 검토를 구분한다.

- [rtl/hbf/hbf_sync.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync.sv#L1)
- [rtl/hbf/hbf_sync_rst.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_rst.sv#L1)
- [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83)

## 추적

[시험·증거·보류 사유](V-sys-S37.md) → [system · 별도 판정](PNR-system.md)

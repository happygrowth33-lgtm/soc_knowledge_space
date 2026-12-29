# Identify incompatible hardware revisions

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S38` · [Guide](../guide.md) · [Design status](../../index.html)

Mix supported and unsupported revisions. Confirm that firmware detects the interface version before enabling traffic.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S38)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S38 → [V-sys-S38](V-sys-S38.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S38.md) for this requirement.

## 설계 기록 · 생산 리비전 혼합과 인터페이스 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S38` → [검증 gap](V-sys-S38.md)

## 판정할 조건

지원하는 베이스·코어·계산 다이 리비전 조합만 기동하며 비호환 조합은 첫 쓰기 전에 진단 가능하게 중단한다.

## 출처

docs/design/hbf_die.md:162 · docs/design/soc.md:265

## 구현 기준선

`unknown` · 표 버전 검사와 전체 다이 호환성 관리는 별개다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S38.md) → [system · 별도 판정](PNR-system.md)

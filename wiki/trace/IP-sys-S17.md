# Block alternate paths when direct access is off

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md)

`IP-sys-S17` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise all documented control paths and verify that a disabled test port remains inaccessible.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S17)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S17 → [V-sys-S17](V-sys-S17.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S17.md) for this requirement.

## 설계 기록 · DA 비활성 조건에서 우회 접근 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S17` → [검증 gap](V-sys-S17.md)

## 판정할 조건

DA[12]가 낮거나 LOCKOUT이 활성인 동안 DA를 통한 명령·데이터 관측 및 쓰기 효과가 없어야 한다.

## 출처

HBF07.p088.b07.s01 · HBF07.p088.b09.s01 · HBF07.p088.b12.s02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 88

## 구현 기준선

`partial` · DA 미지원 방침을 실제 패드 연결과 함께 검증해야 한다.

- [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

## 추적

[시험·증거·보류 사유](V-sys-S17.md) → [missing · 별도 판정](PNR-missing.md)

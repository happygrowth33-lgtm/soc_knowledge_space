# Keep direct access locked

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`IP-sys-S16` · [Guide](../guide.md) · [Design status](../../index.html)

Set the access lock and check that subsequent requests cannot clear it before the permitted reset.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S16)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S16 → [V-sys-S16](V-sys-S16.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89)

Review the [subsystem test](SS-TEST.md) and [Passed](V-sys-S16.md) for this requirement.

## 설계 기록 · DA 접근 잠금 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S16` → [검증 pass](V-sys-S16.md)

## 판정할 조건

LOCKOUT을 1로 쓴 후 리셋으로 해제할 수 없고 전원 제거 후에만 초기화된다.

## 출처

HBF07.p089.b01.s01 · HBF07.p089.b01.s04

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 89

## 구현 기준선

`full` · 잠금 비트의 유지 동작에 한정한다. DA 실제 차단은 별도다.

- [rtl/hbf/hbf_csr_regs.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L252)
- [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

## 추적

[시험·증거·보류 사유](V-sys-S16.md) → [missing · 별도 판정](PNR-missing.md)

## FW 레지스터

[LOCKOUT](../fw/registers.md#lockout)

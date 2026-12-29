# Read the boot settings and device identity

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md)

`IP-sys-S07` · [Guide](../guide.md) · [Design status](../../index.html)

Check each strap combination and compare the reported identity with the physical configuration.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S07)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S07 → [V-sys-S07](V-sys-S07.md)

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md) · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S07.md) for this requirement.

## 설계 기록 · 기동 스트랩과 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S07` → [검증 gap](V-sys-S07.md)

## 판정할 조건

지원 스트랩별 실제 기동 모드와 호스트가 읽은 장치 ID가 승인된 구성표에 일치한다.

## 출처

HBF07.p020.t02.r09 · HBF07.p021.b01.s06

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 20, 21

## 구현 기준선

`partial` · 현 RTL은 스트랩을 읽지만 기동 모드 선택까지 연결하지 않는다.

- [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132)
- [rtl/hbf/hbf_base_die.sv L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L43)

## 추적

[시험·증거·보류 사유](V-sys-S07.md) → [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [package · 별도 판정](PNR-package.md)

# Generate stable clocks from the external reference

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`IP-sys-S05` · [Guide](../guide.md) · [Design status](../../index.html)

Check the input frequency, internal clock conversion and startup behavior before releasing reset.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S05)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S05 → [V-sys-S05](V-sys-S05.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L163](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L163) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S05.md) for this requirement.

## 설계 기록 · 외부 기준 클록과 내부 변환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S05` → [검증 gap](V-sys-S05.md)

## 판정할 조건

100 MHz 외부 기준에서 필요한 내부 기준 및 800 MHz UCIe 사이드밴드 클록을 만들고 lock 이전에 사용하지 않는다.

## 출처

HBF07.p020.t02.r04 · HBF07.p080.b03.s01 · HBF07.p084.b06.s01 · docs/design/hbf_die.md:163

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 20, 80, 84

## 구현 기준선

`partial` · 내부 refclk 포트만으로 외부 PLL과 지터 허용치를 입증할 수 없다.

- [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

## 추적

[시험·증거·보류 사유](V-sys-S05.md) → [package · 별도 판정](PNR-package.md)

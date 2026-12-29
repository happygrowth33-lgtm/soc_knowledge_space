# Generate stable clocks from the external reference

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`V-sys-S05` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the input frequency, internal clock conversion and startup behavior before releasing reset.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S05)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S05](IP-sys-S05.md) → V-sys-S05

## Source and evidence

[hbf_die.md L163](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L163) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 외부 기준 클록과 내부 변환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S05](IP-sys-S05.md) → V-sys-S05

**검증 기준선 · gap**

내부 refclk 포트만으로 외부 PLL과 지터 허용치를 입증할 수 없다.

클록 주파수·지터·정지 및 재획득 조건을 적용해 PLL lock과 리셋 순서를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

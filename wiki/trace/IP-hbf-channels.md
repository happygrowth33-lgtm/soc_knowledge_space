# Keep all 16 channels independent

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`IP-hbf-channels` · [Guide](../guide.md) · [Design status](../../index.html)

Run all 16 channels together. Changing one clock or resetting one channel must leave the other channels’ data and state intact.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/channels)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → IP-hbf-channels → [V-hbf-channels](V-hbf-channels.md)

Physical design · [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · [system](PNR-system.md)

## Source and acceptance

[hbf_requirements.toml L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L16) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.17](../../raw/hbf.pdf#page=17) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115)

Review the [subsystem test](SS-IO.md) and [Needs evidence](V-hbf-channels.md) for this requirement.

## 설계 기록 · 독립 클록으로 동작하는 16개 채널

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → `need/channels` → [검증 gap](V-hbf-channels.md)

## 판정할 조건

16개 채널을 함께 구동하고 서로 다른 클록·리셋에서 대상 외 요청, 데이터 손실 및 다른 채널의 상태 변화가 0건이어야 한다.

## 출처

ontology/hbf_requirements.toml:16

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 16, 17, 18, 19, 112, 115

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`full` · NCH 기본값이 16이고 채널별 링크 클록과 리셋을 분리한다.

- [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- [rtl/hbf/hbf_base_die.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L170)

## 추적

[시험·증거·보류 사유](V-hbf-channels.md) → [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md)

## 관련 신규 조건

[NAND-BW-03](IP-NAND-BW-03.md) · [UCIE-TOP](IP-UCIE-TOP.md)

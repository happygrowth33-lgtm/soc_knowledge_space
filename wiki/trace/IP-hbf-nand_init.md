# Prepare the flash before serving requests

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-hbf-nand_init` · [Guide](../guide.md) · [Design status](../../index.html)

Initialize the core dies and rebuild the required mapping state. Keep user traffic out until the channel is ready.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/nand_init)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-hbf-nand_init → [V-hbf-nand_init](V-hbf-nand_init.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_requirements.toml L184](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L184) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84) · [HBF 0.7.0 p.123](../../raw/hbf.pdf#page=123)

Review the [subsystem test](SS-BOOT.md) and [Needs evidence](V-hbf-nand_init.md) for this requirement.

## 설계 기록 · 전원 인가 후 NAND 초기화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `need/nand_init` → [검증 gap](V-hbf-nand_init.md)

## 판정할 조건

전원 인가 직후 불량표와 매핑을 복원한다. 연속 기동·무응답·기록 중단에서 준비 전 접근 차단 및 복원 또는 실패 보고를 확인한다.

## 출처

ontology/hbf_requirements.toml:184

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`partial` · 초기화 상태기가 있으나 연속 기동에서 응답 없는 테이블 플레인이 겹치는 예외가 남는다.

- [rtl/hbf/hbf_boot.sv L410](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L410)
- [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614)

## 추적

[시험·증거·보류 사유](V-hbf-nand_init.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

# Define what the HBF core die must deliver

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`IP-NAND-REF-05` · [Guide](../guide.md) · [Design status](../../index.html)

Start with a 4 KiB logical page, 128 independent planes per channel and a 2 µs sense time. Confirm the pins, timing and concurrency rules with the supplier.

**Original review note** · The core die is a project model. Confirm its interface with the supplier and test a physical sample.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-05)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → IP-NAND-REF-05 → [V-NAND-REF-05](V-NAND-REF-05.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md) · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-PROFILE.md) and [Blocked](V-NAND-REF-05.md) for this requirement.

## 설계 기록 · HBF 내부 코어 계약

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → NAND-REF-05 → [차단](V-NAND-REF-05.md)

**신규 설계 조건 · 검토 초안**

4 KiB 논리 페이지, 128개 독립 플레인/채널, tR 2 µs를 초기 가정으로 둔다. 실제 핀·래치·센스·상태·명령 중첩 계약을 버전으로 고정한다.

## 근거와 적용 판본

[HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N01](IP-nand-N01.md) · [nand/N20](IP-nand-N20.md) · [nand/N27](IP-nand-N27.md)

검토할 코드 · [rtl/hbf/hbf_cmd.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_cmd.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · NAND-REF-05

FW 관측점 · [GEO_R1](../fw/registers.md#geo_r1) · [GEO_R2](../fw/registers.md#geo_r2)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-REF-05.md) → [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md)

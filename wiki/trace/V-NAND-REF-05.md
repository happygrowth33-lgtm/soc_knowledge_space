# Define what the HBF core die must deliver

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`V-NAND-REF-05` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Start with a 4 KiB logical page, 128 independent planes per channel and a 2 µs sense time. Confirm the pins, timing and concurrency rules with the supplier.

**Original review note** · The core die is a project model. Confirm its interface with the supplier and test a physical sample.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-05)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [IP-NAND-REF-05](IP-NAND-REF-05.md) → V-NAND-REF-05

## Source and evidence

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [NAND selection](SS-PROFILE.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[media](PNR-media.md) · External review

## 설계 기록 · HBF 내부 코어 계약

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [NAND-REF-05](IP-NAND-REF-05.md) → V-NAND-REF-05

**신규 검증 · 차단**

내부 코어는 프로젝트 모델이다. 공급사 계약과 실물이 필요하다.

## 시험과 합격 기준

핀 수준 트레이스에서 요청마다 대상·반환 순서·busy 창을 외부 계약과 대조하고 잘못된 계약 버전의 기동을 거부한다.

## 기존 시험을 조사할 출발점

[nand/N01](V-nand-N01.md) · [nand/N20](V-nand-N20.md) · [nand/N27](V-nand-N27.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)

# Measure all 16 channels at once

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`V-NAND-BW-03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Count useful completed bytes over the same interval. Each channel must sustain 192 GB/s for a total of 3,072 GB/s. Exclude retries, headers and padding.

**Original review note** · We need a physical multichannel setup and measurements for the PHY, yield and thermal limits.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-BW-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [IP-NAND-BW-03](IP-NAND-BW-03.md) → V-NAND-BW-03

## Source and evidence

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [NAND bandwidth](SS-SUPPLY.md)

### Physical targets

[hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)<br>[system](PNR-system.md) · External review

## 설계 기록 · 전 채널 SG3 유효 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [NAND-BW-03](IP-NAND-BW-03.md) → V-NAND-BW-03

**신규 검증 · 차단**

실물 다중 채널, 수율·열 조건과 PHY 증거가 없다.

## 시험과 합격 기준

주소별 중복을 제거한 완료 바이트와 시간을 전 채널에서 기록한다. 한 채널이라도 미달하거나 데이터 오류가 있으면 실패다.

## 기존 시험을 조사할 출발점

[need/rate](V-hbf-rate.md) · [need/channels](V-hbf-channels.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_base_die_ch · not_run](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md)

[상태 해석](../method.md)

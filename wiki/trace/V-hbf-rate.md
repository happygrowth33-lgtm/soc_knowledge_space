# Sustain 3.072 TB/s from one HBF stack

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`V-hbf-rate` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

At speed grade 3, all 16 channels must deliver at least 192 GB/s each. Measure them over the same interval and count each completed byte once.

**Original review note** · The adapter moved raw data at the target rate. We still need to measure useful reads on all 16 channels at once.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/rate)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [IP-hbf-rate](IP-hbf-rate.md) → V-hbf-rate

## Source and evidence

[hbf_requirements.toml L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L22) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Integration test · [Channel bandwidth](SS-IO.md)

### Physical targets

[hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 스택당 3.072 TB/s 읽기 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [need/rate](IP-hbf-rate.md) → V-hbf-rate

**검증 기준선 · gap**

입력 변경 3건 · 근거 부족 1건

SG3에서 16채널을 동시에 읽어 채널별 유효 대역폭 192 GB/s 이상, 스택 합계 3.072 TB/s 이상을 같은 계측 창에서 충족한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md)

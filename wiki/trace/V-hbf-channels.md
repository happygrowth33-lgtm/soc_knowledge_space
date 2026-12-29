# Keep all 16 channels independent

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`V-hbf-channels` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Run all 16 channels together. Changing one clock or resetting one channel must leave the other channels’ data and state intact.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/channels)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [IP-hbf-channels](IP-hbf-channels.md) → V-hbf-channels

## Source and evidence

[hbf_requirements.toml L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L16) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.17](../../raw/hbf.pdf#page=17) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115)

Integration test · [Channel bandwidth](SS-IO.md)

### Physical targets

[hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 독립 클록으로 동작하는 16개 채널

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [need/channels](IP-hbf-channels.md) → V-hbf-channels

**검증 기준선 · gap**

입력 변경 5건

16개 채널을 함께 구동하고 서로 다른 클록·리셋에서 대상 외 요청, 데이터 손실 및 다른 채널의 상태 변화가 0건이어야 한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/channels_625 | test/tb/hbf_die/test_rst.py::test_rst_types | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/channels |

### 기록된 실행 명령

```sh
python tb/hbf_die/run.py rst NCH=3
```

## 관련 배치·배선

[hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md)

# Select a supported link speed

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`V-hbf-grades` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check 8, 16 and 32 GT/s and the supported combinations of one, two or four AXI ports per channel. Reject configurations the device does not advertise.

**Original review note** · Check all three speeds on the integrated link. A speed setting alone cannot confirm the physical rate.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/grades)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [IP-hbf-grades](IP-hbf-grades.md) → V-hbf-grades

## Source and evidence

[hbf_requirements.toml L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L28) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.29](../../raw/hbf.pdf#page=29) · [HBF 0.7.0 p.30](../../raw/hbf.pdf#page=30) · [HBF 0.7.0 p.32](../../raw/hbf.pdf#page=32) · [HBF 0.7.0 p.35](../../raw/hbf.pdf#page=35) · [HBF 0.7.0 p.54](../../raw/hbf.pdf#page=54) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.67](../../raw/hbf.pdf#page=67) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70)

Integration test · [Channel bandwidth](SS-IO.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## 설계 기록 · 속도 등급과 채널별 AXI 포트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [need/grades](IP-hbf-grades.md) → V-hbf-grades

**검증 기준선 · gap**

일부 경로만 확인 · 포트 수와 등급 설정이 있으나 세 속도에 대응하는 전체 PHY가 통합되지 않았다.

지원 형상별 AXI 1·2·4포트를 시험하고 SG1·2·3의 8·16·32 GT/s와 0.384·1.536·3.072 TB/s를 각각 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/grades_2976 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/grades |
| clause/grades_2976 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/grades |
| clause/grades_2976 | test/tb/hbf_csr/test_regs.py::settings_reach_their_places | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/grades |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

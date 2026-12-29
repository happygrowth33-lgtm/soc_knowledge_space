# Report the actual flash layout

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md)

`V-hbf-geometry` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the reported die, plane, block and page counts with the address decoder. Probe the first and last addresses of each region.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/geometry)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [IP-hbf-geometry](IP-hbf-geometry.md) → V-hbf-geometry

## Source and evidence

[hbf_requirements.toml L235](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L235) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.22](../../raw/hbf.pdf#page=22) · [HBF 0.7.0 p.23](../../raw/hbf.pdf#page=23) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.63](../../raw/hbf.pdf#page=63) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.113](../../raw/hbf.pdf#page=113) · [HBF 0.7.0 p.114](../../raw/hbf.pdf#page=114)

Integration test · [Channel bandwidth](SS-IO.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## 설계 기록 · 다이·플레인·페이지 구성 정보

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [need/geometry](IP-hbf-geometry.md) → V-hbf-geometry

**검증 기준선 · gap**

입력 변경 2건

지원 형상별 다이·플레인·블록·페이지 수와 용량을 실제 주소 디코딩 및 경계 주소 결과와 대조한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/geometry_2562 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/geometry |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

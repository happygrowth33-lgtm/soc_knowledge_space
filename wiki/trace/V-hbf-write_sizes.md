# Build a full page from smaller writes

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`V-hbf-write_sizes` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Assemble aligned 64-byte to 4 KiB fragments into a single page. Reject bad addresses, lengths and end markers without saving any of the rejected data.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_sizes)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-write_sizes](IP-hbf-write_sizes.md) → V-hbf-write_sizes

## Source and evidence

[hbf_requirements.toml L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L40) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.112](../../raw/hbf.pdf#page=112) · [HBF 0.7.0 p.113](../../raw/hbf.pdf#page=113) · [HBF 0.7.0 p.114](../../raw/hbf.pdf#page=114)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## 설계 기록 · 64 B 조각을 모아 4 KiB 쓰기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/write_sizes](IP-hbf-write_sizes.md) → V-hbf-write_sizes

**검증 기준선 · gap**

일부 경로만 확인 · AWLEN과 주소 경계를 검사하지만 AWLEN과 다른 WLAST를 독립 검사하지 않는다.

64 B~4 KiB의 정렬 조각을 완전한 페이지로 모은다. 잘못된 길이·주소·WLAST를 검출하고 거부된 데이터가 기록되지 않아야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/write_sizes_612 | test/tb/hbf_wr/test_hbf_wr.py::all_planes | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_2447 | test/tb/hbf_wr/test_hbf_wr.py::fields | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_546 | test/tb/hbf_wr/test_hbf_wr.py::fields | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_546_2 | test/tb/hbf_wr/test_hbf_wr.py::one_page | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_2270 | test/tb/hbf_wr/test_hbf_wr.py::singles | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_2270_3 | test/tb/hbf_wr/test_hbf_wr.py::singles | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_612 | test/tb/hbf_wr/test_hbf_wr.py::singles | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |
| clause/write_sizes_612 | test/tb/hbf_wr/test_hbf_wr.py::storm_plain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_sizes |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

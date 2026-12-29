# Let firmware configure and inspect each channel

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`V-hbf-mmio` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check register addresses, reset values, read and write permissions, reserved bits and side effects.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/mmio)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-mmio](IP-hbf-mmio.md) → V-hbf-mmio

## Source and evidence

[hbf_requirements.toml L241](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L241) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.68](../../raw/hbf.pdf#page=68) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.71](../../raw/hbf.pdf#page=71) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.73](../../raw/hbf.pdf#page=73) · [HBF 0.7.0 p.74](../../raw/hbf.pdf#page=74) · [HBF 0.7.0 p.75](../../raw/hbf.pdf#page=75) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [HBF 0.7.0 p.77](../../raw/hbf.pdf#page=77) · [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 채널 제어와 상태 레지스터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/mmio](IP-hbf-mmio.md) → V-hbf-mmio

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

전체 등록 오프셋의 초기값, 접근권한, 예약 비트, 마스크 및 쓰기 부작용을 채널별로 검증한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/mmio_2954 | test/tb/hbf/test_hbf_read.py::long_list | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/mmio |
| clause/mmio_2954 | test/tb/hbf/test_hbf_read.py::long_list | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/mmio |
| clause/mmio_2954 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/mmio |
| clause/mmio_2954 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/mmio |
| clause/mmio_3033 | test/tb/hbf_blk/test_hbf_blk.py::settings_at_any_moment | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/mmio |
| clause/mmio_3033 | test/tb/hbf_blk/test_hbf_blk.py::settings_at_any_moment | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/mmio |
| clause/mmio_3033 | test/tb/hbf_blk/test_hbf_blk.py::settings_at_any_moment | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/mmio |
| clause/mmio_3130 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3130 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3130 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3130 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3320 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3320 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3320 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3320 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3111 | test/tb/hbf_csr/test_cmd.py::reset_command | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3082 | test/tb/hbf_csr/test_cmd.py::stop | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_2882 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3189 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_2882 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_2926 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3038 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3038 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3033 | test/tb/hbf_csr/test_regs.py::read_settings_wait | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3266 | test/tb/hbf_csr/test_regs.py::settings_reach_their_places | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3094 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3130 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3770 | test/tb/hbf_csr/test_regs.py::things_that_happen | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3082 | test/tb/hbf_csr/test_route.py::on_and_off | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3033 | test/tb/hbf_csr/test_route.py::settings_under_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3770 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/mmio |
| clause/mmio_3770 | test/tb/hbf_die/test_review_rst.py::test_review_200mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/mmio |
| clause/mmio_5171 | test/tb/hbf_wr/test_hbf_wr.py::late | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/mmio |
| clause/mmio_5171 | test/tb/hbf_wr/test_hbf_wr.py::late_long | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/mmio |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=4-10 CASE=random|settings_at python tb/hbf_blk/run.py blk PL_LG=4
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_boot/run.py therm
python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
python tb/hbf_die/run.py review
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)

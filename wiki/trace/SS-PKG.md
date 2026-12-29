# Die and package

`SS-PKG` · [Guide](../guide.md) · [Design status](../../index.html)

Check the fit, timing, power and thermal limits of the assembled package.

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-PKG · [Open this subsystem](../../index.html#arch/SS-PKG)

## Sources and test procedure

[HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

**Test setup** · Compare the assembled die order, mirrored connections and bump coordinates against the package netlist. Test continuity before and after thermal cycling.

**Pass criterion** · Every required signal reaches its intended endpoint without a short or open. Record resistance change against the agreed assembly limits. Missing limits keep qualification open.

**Save for review** · Assembly revision, coordinate comparison, continuity and resistance measurements, thermal cycle record

Example · [tsv/T23](IP-tsv-T23.md) → [Needs evidence](V-tsv-T23.md) → [package](PNR-package.md) · Separate scope

## Baseline review · 13 requirements

13 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/outline](IP-hbf-outline.md) | [hbf_requirements.toml L323](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L323) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [+1 more](IP-hbf-outline.md) | Compare the 16 × 10.975 mm outline and four groups of four UCIe modules with the final placement and bump coordinates. | [Needs evidence](V-hbf-outline.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T23](IP-tsv-T23.md) | [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) | Compare the assembled stack against its intended die order, orientation and signal map. | [Needs evidence](V-tsv-T23.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T24](IP-tsv-T24.md) | [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | Measure delay, crosstalk and skew on the extracted stack interconnect across operating corners. | [Needs evidence](V-tsv-T24.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T25](IP-tsv-T25.md) | [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) | Check the current in power vias and the return path under simultaneous activity. | [Needs evidence](V-tsv-T25.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T26](IP-tsv-T26.md) | [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | Check stress keep-out areas and bond alignment against the assembly limits. | [Needs evidence](V-tsv-T26.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T27](IP-tsv-T27.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Measure continuity and resistance before and after temperature cycling. | [Needs evidence](V-tsv-T27.md) | [package](PNR-package.md) · Separate scope |
| [tsv/T28](IP-tsv-T28.md) | [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35) | Compare repair coverage and assembly yield for the proposed spare allocation using measured fault patterns. | [Needs evidence](V-tsv-T28.md) | [package](PNR-package.md) · Separate scope |
| [sys/S25](IP-sys-S25.md) | [HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109) | Check external pins and connections between dies against the limits for their own package interfaces. | [Needs evidence](V-sys-S25.md) | [package](PNR-package.md) · Separate scope |
| [sys/S26](IP-sys-S26.md) | [HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109) | Confirm that the external protection network covers each required power path. | [Needs evidence](V-sys-S26.md) | [package](PNR-package.md) · Separate scope |
| [sys/S27](IP-sys-S27.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Trace the failure-rate estimates to sample size, operating conditions and measured device life. | [Needs evidence](V-sys-S27.md) | [package](PNR-package.md) · Separate scope |
| [sys/S28](IP-sys-S28.md) | [HBF 0.7.0 p.17](../../raw/hbf.pdf#page=17) | Record screening results, die identity and assembly stage so a failed stack can be traced to its components. | [Needs evidence](V-sys-S28.md) | [package](PNR-package.md) · Separate scope |
| [sys/S29](IP-sys-S29.md) | [soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295) · [soc.md L373](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L373) | Measure timing, voltage and temperature together under the most demanding supported workload. | [Needs evidence](V-sys-S29.md) | [package](PNR-package.md) · Separate scope |
| [sys/S30](IP-sys-S30.md) | [hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295) | Compare the final pin assignment, orientation and electrical connections with the board design. | [Needs evidence](V-sys-S30.md) | [package](PNR-package.md) · Separate scope |

## 설계 기록 · 다이와 패키지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-PKG

배치 제약, 전기·열 여유, 정렬, 접합과 신뢰성의 한계를 실측과 물리 설계로 교차 확인한다.

13건 · gap 13

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/outline](IP-hbf-outline.md) | 베이스 다이 크기와 모듈 배치 | partial | [gap](V-hbf-outline.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T23](IP-tsv-T23.md) | 적층 순서와 미러링 연결성 | unknown | [gap](V-tsv-T23.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T24](IP-tsv-T24.md) | TSV 지연·누화·스큐 예산 | unknown | [gap](V-tsv-T24.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T25](IP-tsv-T25.md) | 전원 TSV 전류와 접지 귀환 | unknown | [gap](V-tsv-T25.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T26](IP-tsv-T26.md) | 응력 금지영역과 본딩 정렬 | unknown | [gap](V-tsv-T26.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T27](IP-tsv-T27.md) | 열 사이클 후 접속 신뢰성 | unknown | [gap](V-tsv-T27.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T28](IP-tsv-T28.md) | 적층 수율과 예비선 정책 | unknown | [gap](V-tsv-T28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S25](IP-sys-S25.md) | 외부·다이 간 범프 ESD 등급 구분 | unknown | [gap](V-sys-S25.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S26](IP-sys-S26.md) | 전원 범프의 외부 보호 | unknown | [gap](V-sys-S26.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S27](IP-sys-S27.md) | MTBF와 연간 고장률 근거 | unknown | [gap](V-sys-S27.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S28](IP-sys-S28.md) | 다이별 선별과 적층 단계별 추적 | unknown | [gap](V-sys-S28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S29](IP-sys-S29.md) | 전원·열·타이밍 동시 최악 조건 | unknown | [gap](V-sys-S29.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S30](IP-sys-S30.md) | 조립·보드 연결 최종 일치 | unknown | [gap](V-sys-S30.md) | [package · 별도 판정](PNR-package.md) |

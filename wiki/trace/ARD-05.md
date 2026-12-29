# Build and repair the die stack

`ARD-05` · [Guide](../guide.md) · [Design status](../../index.html)

Find faulty vertical connections, apply repairs at both ends and confirm that the repair survives a restart. Verify the package under load.

SoC requirement · [SOC-05](SOC-05.md)

## Can the assembled stack detect, repair and isolate damaged connections?

A wiring error between dies can corrupt every page on an otherwise functional channel. The test must locate a fault and prove that both ends use the same replacement.

**Source references** · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.86](../../raw/hbf.pdf#page=86) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

### Operating conditions

The HBF specification calls for defect detection and redundancy mapping. One spare for 32 signals is a project proposal. Its coverage, area and yield require separate evidence.

### What must pass

Inject every single-wire fault in a repair group. Read the map at both ends, restart and verify the first transfer. When faults exceed spare capacity, prevent use of the bad path and report which group failed. Check the assembled pin map against package data.

### Firmware responsibilities

Capture repair capabilities, the requested channel, the map before and after repair, the result code and the first post-reset read. Keep diagnostic access available while a path is faulty.

### What remains open

Obtain the assembly netlist, measured vertical interconnect behavior and thermal cycling results. Block routing cannot establish continuity or yield in the finished package.

## From the SoC to the physical blocks

36 requirements across 3 subsystems · 1 deferred · 32 need evidence · 3 passed

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-TSV · Vertical connections](SS-TSV.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | [tsv/T04](IP-tsv-T04.md) | Diagnostics identify the failed signal and location. Correct paths retain bit order and tags. A fault on one plane leaves unaffected traffic intact. | [Needs evidence](V-tsv-T04.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-REPAIR · Lane repair](SS-REPAIR.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | [tsv/T11](IP-tsv-T11.md) | One fault maps to exactly one spare at both ends before traffic starts. Multiple faults beyond capacity raise an explicit failure and block the damaged path. | [Needs evidence](V-tsv-T11.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-PKG · Die and package](SS-PKG.md) | [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | [tsv/T23](IP-tsv-T23.md) | Every required signal reaches its intended endpoint without a short or open. Record resistance change against the agreed assembly limits. Missing limits keep qualification open. | [Needs evidence](V-tsv-T23.md) | [package](PNR-package.md) · Separate scope |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [missing](PNR-missing.md) | Separate scope | 20 | — |
| [package](PNR-package.md) | Separate scope | 16 | — |
| [hbf_cmd](PNR-hbf_cmd.md) | Block accepted | 3 | — |
| [hbf_die_pins](PNR-hbf_die_pins.md) | Block accepted | 3 | — |

Related goals · [ARD-03](ARD-03.md) · [ARD-06](ARD-06.md) · [ARD-10](ARD-10.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-05)

## 설계 기록 · 적층, TSV와 물리 통합

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

코어 다이와 베이스 다이 사이의 신호를 보존하고 적층 이후의 결함을 검출·격리한다.

## 근거

HBF 물리 인터페이스, TSV 검토표와 패키지 설계

## 배정된 SoC 요구사항

[SOC-05](SOC-05.md) · 수직 연결 순서, 불량선 진단, 수리 표의 원자성과 재기동을 검증한다. 제조·조립 조건에서 지연, 전류, 열과 수율의 근거를 확보한다.

## 검토 조건

32+1 예비선은 프로젝트 제안이다. 단일 블록 배치·배선과 완성 다이 또는 패키지 검증을 구분한다.

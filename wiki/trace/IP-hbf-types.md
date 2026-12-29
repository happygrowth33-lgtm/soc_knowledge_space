# Send each command to the right destination

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`IP-hbf-types` · [Guide](../guide.md) · [Design status](../../index.html)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/types)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-hbf-types → [V-hbf-types](V-hbf-types.md)

Physical design · [hbf_route](PNR-hbf_route.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[hbf_requirements.toml L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L46) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61)

Review the [subsystem test](SS-AOU.md) and [Needs evidence](V-hbf-types.md) for this requirement.

## 설계 기록 · AxUSER의 명령 종류 구분

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `need/types` → [검증 gap](V-hbf-types.md)

## 판정할 조건

AxUSER별 플래시·스크래치패드·관리 요청과 예약값에 대해 올바른 분기, 응답 유형 및 미지원 오류를 확인한다.

## 출처

ontology/hbf_requirements.toml:46

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 41, 42, 43, 61

## 구현 기준선

`full` · 요청을 플래시·관리·로컬 처리로 분기하고 응답 필드에 반영한다.

- [rtl/hbf/hbf_route.sv L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L270)
- [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386)
- [rtl/hbf/hbf_wr_ans.sv L389](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L389)

## 추적

[시험·증거·보류 사유](V-hbf-types.md) → [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

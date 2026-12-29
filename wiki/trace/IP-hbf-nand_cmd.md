# Schedule flash operations without collisions

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`IP-hbf-nand_cmd` · [Guide](../guide.md) · [Design status](../../index.html)

Compete reads, programs and erases at the busy boundary. No command may run twice or claim a plane that is already in use.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/nand_cmd)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-hbf-nand_cmd → [V-hbf-nand_cmd](V-hbf-nand_cmd.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_requirements.toml L142](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L142) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61)

Review the [subsystem test](SS-CMD.md) and [Needs evidence](V-hbf-nand_cmd.md) for this requirement.

## 설계 기록 · NAND 명령과 스케줄링

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `need/nand_cmd` → [검증 gap](V-hbf-nand_cmd.md)

## 판정할 조건

읽기·프로그램·지우기 경쟁, 최대 동시성 및 busy 경계에서 불법 명령, 이중 발행, 데이터 혼선이 없어야 한다.

## 출처

ontology/hbf_requirements.toml:142

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19, 58, 61

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`full` · 플레인별 사용 상태와 지우기·프로그램 허가를 중재한다.

- [rtl/hbf/hbf_cmd.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L126)
- [rtl/hbf/hbf_cmd.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L228)
- [rtl/hbf/hbf_wr_pln.sv L165](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L165)

## 추적

[시험·증거·보류 사유](V-hbf-nand_cmd.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## 관련 신규 조건

[NAND-ONFI-03](IP-NAND-ONFI-03.md)

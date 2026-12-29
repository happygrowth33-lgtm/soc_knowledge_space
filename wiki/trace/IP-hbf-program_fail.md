# Recover from a failed page program

**Micro Architecture Planning** · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`IP-hbf-program_fail` · [Guide](../guide.md) · [Design status](../../index.html)

Report the failure, isolate the affected data and verify that unrelated pages remain readable.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/program_fail)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-program_fail → [V-hbf-program_fail](V-hbf-program_fail.md)

Physical design · [hbf_dat](PNR-hbf_dat.md) · [hbf_blk](PNR-hbf_blk.md)

## Source and acceptance

[hbf_requirements.toml L122](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L122) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Review the [subsystem test](SS-WRITE.md) and [Passed](V-hbf-program_fail.md) for this requirement.

## 설계 기록 · 프로그램 실패 후 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/program_fail` → [검증 pass](V-hbf-program_fail.md)

## 판정할 조건

프로그램 실패를 강제하여 페이지 0부터의 재기록, 명령별 오류 0x7 및 후속 페이지 0x6 정보 2 및 예비 블록 소진 처리를 비교한다. 성공으로 오보고한 페이지가 없어야 한다.

## 출처

ontology/hbf_requirements.toml:122

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 62, 122

## 구현 기준선

`full` · 프로그램 실패를 받아 불량 상태와 대체 블록을 관리한다.

- [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)

## 추적

[시험·증거·보류 사유](V-hbf-program_fail.md) → [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md)

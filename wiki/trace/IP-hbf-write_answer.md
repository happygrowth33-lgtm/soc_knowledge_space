# Acknowledge a write only when it finishes

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`IP-hbf-write_answer` · [Guide](../guide.md) · [Design status](../../index.html)

Send one AXI write response after the data is stored or a final error is known. Check stalls and repeated IDs.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_answer)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → IP-hbf-write_answer → [V-hbf-write_answer](V-hbf-write_answer.md)

Physical design · [hbf_dat](PNR-hbf_dat.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[hbf_requirements.toml L128](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L128) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62)

Review the [subsystem test](SS-WRITE.md) and [Needs evidence](V-hbf-write_answer.md) for this requirement.

## 설계 기록 · 플래시 저장 후 쓰기 응답

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → `need/write_answer` → [검증 gap](V-hbf-write_answer.md)

## 판정할 조건

요청마다 저장 완료 또는 확정 오류 뒤에 B 응답을 정확히 한 번 내보낸다. 정지와 ID 재사용에서도 조기·중복·누락 응답은 허용하지 않는다.

## 출처

ontology/hbf_requirements.toml:128

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 42, 58

## 관련 설계 노트

- [읽기 도중 매핑 변경과 쓰기 지연](../retry.md) · HBF p. 19, 41, 60

## 구현 기준선

`full` · 프로그램 단계와 응답 큐가 분리되어 있고 응답 상태와 역압을 처리한다.

- [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384)
- [rtl/hbf/hbf_wr_ans.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L390)
- [rtl/hbf/hbf_wr_pln.sv L272](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L272)

## 추적

[시험·증거·보류 사유](V-hbf-write_answer.md) → [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)

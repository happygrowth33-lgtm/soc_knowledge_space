# Save the mapping before shutdown

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-hbf-stop` · [Guide](../guide.md) · [Design status](../../index.html)

Stop accepting work, finish pending operations and save the mapping. Verify the shutdown status and recovered data at the next boot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/stop)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-hbf-stop → [V-hbf-stop](V-hbf-stop.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_requirements.toml L285](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L285) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Review the [subsystem test](SS-BOOT.md) and [Needs evidence](V-hbf-stop.md) for this requirement.

## 설계 기록 · 정상 종료와 테이블 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `need/stop` → [검증 gap](V-hbf-stop.md)

## 판정할 조건

종료 시 신규 요청을 차단하고 미완료 명령과 메타데이터 저장을 마친다. 재시작 시 복원값과 종료 상태를 대조한다.

## 출처

ontology/hbf_requirements.toml:285

## 구현 기준선

`full` · 종료 요청 시 정지와 테이블 복원을 처리한다.

- [rtl/hbf/hbf_boot.sv L632](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L632)
- [rtl/hbf/hbf_boot.sv L788](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L788)

## 추적

[시험·증거·보류 사유](V-hbf-stop.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

## FW 레지스터

[BUCC](../fw/registers.md#bucc) · [BUCSTS](../fw/registers.md#bucsts) · [STAT](../fw/registers.md#stat) · [COPY](../fw/registers.md#copy)

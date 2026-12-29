# Expose only the scratchpad capacity that exists

**Micro Architecture Planning** · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`IP-hbf-scratchpad` · [Guide](../guide.md) · [Design status](../../index.html)

If enabled, check capacity, priority and reset behavior. If omitted, report zero capacity and reject access as specified.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/scratchpad)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → IP-hbf-scratchpad → [V-hbf-scratchpad](V-hbf-scratchpad.md)

Physical design · [optional](PNR-optional.md)

## Source and acceptance

[hbf_requirements.toml L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L64) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.116](../../raw/hbf.pdf#page=116)

Review the [subsystem test](SS-IO.md) and [Deferred](V-hbf-scratchpad.md) for this requirement.

## 설계 기록 · 베이스 다이의 스크래치패드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → `need/scratchpad` → [검증 deferred](V-hbf-scratchpad.md)

## 판정할 조건

채택 시 광고 용량 전체를 읽고 쓰며 우선순위와 리셋 보존을 확인한다. 미채택 시 크기 0과 규정 오류를 확인하고 범위 제외를 승인받는다.

## 출처

ontology/hbf_requirements.toml:64

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 16, 57, 58, 116

## 구현 기준선

`deferred` · 미채택 옵션이다. 크기 0의 보고와 명령 거부만으로 SRAM 기능을 인정하지 않는다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-hbf-scratchpad.md) → [optional · 별도 판정](PNR-optional.md)

## FW 레지스터

[SMEMSA](../fw/registers.md#smemsa) · [SMEMSZ](../fw/registers.md#smemsz)

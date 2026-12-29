# Expose only the scratchpad capacity that exists

**Micro Architecture Planning** · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`V-hbf-scratchpad` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

If enabled, check capacity, priority and reset behavior. If omitted, report zero capacity and reject access as specified.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/scratchpad)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [IP-hbf-scratchpad](IP-hbf-scratchpad.md) → V-hbf-scratchpad

## Source and evidence

[hbf_requirements.toml L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L64) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.116](../../raw/hbf.pdf#page=116)

Integration test · [Channel bandwidth](SS-IO.md)

### Physical targets

[optional](PNR-optional.md) · Separate scope

## 설계 기록 · 베이스 다이의 스크래치패드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-IO](SS-IO.md) → [need/scratchpad](IP-hbf-scratchpad.md) → V-hbf-scratchpad

**검증 기준선 · deferred**

미채택 옵션 · 미채택 옵션이다. 크기 0의 보고와 명령 거부만으로 SRAM 기능을 인정하지 않는다.

채택 시 광고 용량 전체를 읽고 쓰며 우선순위와 리셋 보존을 확인한다. 미채택 시 크기 0과 규정 오류를 확인하고 범위 제외를 승인받는다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[optional · 별도 판정](PNR-optional.md)

# Isolate a failed stack

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`V-sys-S34` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Take one stack offline, report its state and measure which operations can still run on the remaining stacks.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S34)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S34](IP-sys-S34.md) → V-sys-S34

## Source and evidence

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 한 스택의 장애 격리와 부분 운전

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S34](IP-sys-S34.md) → V-sys-S34

**검증 기준선 · gap**

제품의 축소 운전 허용 범위와 최대 복구 시간을 먼저 정해야 한다.

4개 중 하나씩 전원을 차단하는 상황을 모사하고 주소 재분배·처리량·교착·오염 여부를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

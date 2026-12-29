# Limit a write test to its selected range

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`V-sys-S19` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Write and read the selected test pattern and compare the data outside the test region before and after.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S19)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S19](IP-sys-S19.md) → V-sys-S19

## Source and evidence

[hbf_test.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L27)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 범위 지정 기록·판독 자가시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S19](IP-sys-S19.md) → V-sys-S19

**검증 기준선 · gap**

어레이 경로와 연결되는 자가시험 엔진이 필요하다.

블록 경계와 인접 보호 영역에 서로 다른 패턴을 배치해 잘못된 수정과 진단 누락을 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

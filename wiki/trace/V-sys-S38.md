# Identify incompatible hardware revisions

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S38` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Mix supported and unsupported revisions. Confirm that firmware detects the interface version before enabling traffic.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S38)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S38](IP-sys-S38.md) → V-sys-S38

## Source and evidence

[hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 생산 리비전 혼합과 인터페이스 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S38](IP-sys-S38.md) → V-sys-S38

**검증 기준선 · gap**

표 버전 검사와 전체 다이 호환성 관리는 별개다.

지원 버전 행렬에서 호환·비호환·미상 장치를 각각 대입하고 기능 협상과 차단 기록을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

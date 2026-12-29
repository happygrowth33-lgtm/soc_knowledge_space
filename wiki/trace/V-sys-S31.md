# Resolve pending DMA transfers after link loss

**Micro Architecture Planning** · [MA-DMA · Channel DMA recovery](../microarchitecture/MA-DMA.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md)

`V-sys-S31` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drop the link partway through a transfer and check that firmware can tell which data was committed.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S31)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S31](IP-sys-S31.md) → V-sys-S31

## Source and evidence

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 미완료 DMA와 링크 단절의 원자성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S31](IP-sys-S31.md) → V-sys-S31

**검증 기준선 · gap**

단일 경로 회복과 전체 패키지 동시 장애를 구분해야 한다.

주소·데이터·응답 단계와 복구 리셋 길이를 교차하고 두 링크 동시 단절까지 원본·완료 수·진행 한계를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

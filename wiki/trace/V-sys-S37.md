# Check every clock and reset crossing

**Micro Architecture Planning** · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`V-sys-S37` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Review each crossing and exercise reset release at different clock phases.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S37)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S37](IP-sys-S37.md) → V-sys-S37

## Source and evidence

[soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290) · [hbf_test.md L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L20)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 클록·리셋 도메인 경계 전수 점검

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S37](IP-sys-S37.md) → V-sys-S37

**검증 기준선 · gap**

동기화 모듈과 최종 배치의 전수 검토를 구분한다.

최종 넷리스트 CDC·RDC 분석과 독립 위상 변화, 클록 정지 및 복귀 시험을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

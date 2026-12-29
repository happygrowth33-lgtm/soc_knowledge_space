# Reuse group numbers only after a step ends

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md)

`V-sys-S33` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Hold a response across a step boundary and check that it cannot complete work for the next group.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S33)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S33](IP-sys-S33.md) → V-sys-S33

## Source and evidence

[soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L284](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L284)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 스텝 경계의 그룹 번호 재사용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S33](IP-sys-S33.md) → V-sys-S33

**검증 기준선 · gap**

테이블 단위 축소 시험이 있다. RTL 스텝 경계와 전체 모델 형상은 미검증이다.

두 다이에서 마지막 반환을 지연하며 그룹 번호와 스텝을 순환시켜 정답과 수락·완료 수를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

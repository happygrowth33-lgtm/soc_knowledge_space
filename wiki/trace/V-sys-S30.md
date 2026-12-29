# Match the assembled package to the board

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S30` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the final pin assignment, orientation and electrical connections with the board design.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S30)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-sys-S30](IP-sys-S30.md) → V-sys-S30

## Source and evidence

[hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 조립·보드 연결 최종 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [sys/S30](IP-sys-S30.md) → V-sys-S30

**검증 기준선 · gap**

패키지 최종 설계와 보드 검증 보고서가 필요하다.

핀 교환과 열·행 반전을 인위적으로 넣어 검출하고 원본의 DRC·LVS 미해결 위반이 없음을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

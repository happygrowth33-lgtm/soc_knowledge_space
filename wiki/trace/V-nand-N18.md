# Choose the newest valid copy after a counter wraps

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`V-nand-N18` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare generations across rollover and reject ambiguous or incomplete copies.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N18)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-nand-N18](IP-nand-N18.md) → V-nand-N18

## Source and evidence

[hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16) · [hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L448)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · 사본 일련번호 순환과 세대 충돌

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [nand/N18](IP-nand-N18.md) → V-nand-N18

**검증 기준선 · gap**

검사합이 같다고 순환 경계의 최신성까지 보장되지는 않는다.

두 사본의 순서·검사합·세대·전원 차단을 교차 주입하고 복구 결정을 기록한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)

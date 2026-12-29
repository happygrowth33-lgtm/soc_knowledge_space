# Recover after power fails during a write or erase

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`IP-nand-N24` · [Guide](../guide.md) · [Design status](../../index.html)

Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N24)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N24 → [V-nand-N24](V-nand-N24.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N24.md) for this requirement.

## 설계 기록 · 프로그램·소거 도중의 전원 차단 내성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N24` → [검증 gap](V-nand-N24.md)

## 판정할 조건

중단된 페이지나 블록을 재사용하기 전 정상 상태를 재확인하며 불확실한 데이터를 유효하게 반환하지 않는다.

## 출처

docs/design/hbf_die.md:76 · rtl/hbf/hbf_boot.sv:12

## 구현 기준선

`partial` · 모델상 전원 차단과 재기록 위반을 확인했다. 소자별 부분 프로그램 특성은 미확인이다.

- [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- [tb/hbf_boot/nand_full.sv L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L296)

## 추적

[시험·증거·보류 사유](V-nand-N24.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-LIFE-02](IP-NAND-LIFE-02.md)

# Overlap sensing and data transfer safely

**Micro Architecture Planning** · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md)

`IP-nand-N20` · [Guide](../guide.md) · [Design status](../../index.html)

Check the read latency and the two data latches. A new sense must leave a transfer in progress intact.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N20)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N20 → [V-nand-N20](V-nand-N20.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54) · [hbf_read.md L56](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L56)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N20.md) for this requirement.

## 설계 기록 · 센스 지연과 이중 래치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N20` → [검증 gap](V-nand-N20.md)

## 판정할 조건

같은 플레인의 앞 페이지가 출력되는 동안 다음 센스가 완료돼도 읽지 않은 래치를 덮지 않는다. 완료 시간은 제품별 tR 범위 안이어야 한다.

## 출처

docs/design/hbf_read.md:54 · docs/design/hbf_read.md:56

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 모델의 래치와 설정 지연을 확인했다. 매체 실측이 필요하다.

- [tb/hbf_boot/nand_full.sv L411](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L411)

## 추적

[시험·증거·보류 사유](V-nand-N20.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-BW-01](IP-NAND-BW-01.md)

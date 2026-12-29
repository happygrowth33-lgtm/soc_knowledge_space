# Keep both NAND models consistent at the pins

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`IP-nand-N27` · [Guide](../guide.md) · [Design status](../../index.html)

Replay the same commands against the two models and compare the pin timing and responses.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N27)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N27 → [V-nand-N27](V-nand-N27.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N27.md) for this requirement.

## 설계 기록 · 레거시·전체 코어 모델 핀 호환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N27` → [검증 gap](V-nand-N27.md)

## 판정할 조건

지원하는 코어 다이 리비전 간에 정상 명령의 핀 의미와 타이밍이 계약에 일치해야 한다.

## 출처

docs/design/hbf_read.md:54

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 기존 모델과 전체 모델의 공통 동작만 비교했다.

- [tb/hbf_boot/test_nand_pair.py L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/test_nand_pair.py#L28)

## 추적

[시험·증거·보류 사유](V-nand-N27.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-REF-05](IP-NAND-REF-05.md) · [NAND-ONFI-02](IP-NAND-ONFI-02.md) · [NAND-ONFI-03](IP-NAND-ONFI-03.md)

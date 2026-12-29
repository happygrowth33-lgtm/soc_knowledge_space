# Check die order and mirrored connections

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-tsv-T23` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the assembled stack against its intended die order, orientation and signal map.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T23)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T23 → [V-tsv-T23](V-tsv-T23.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T23.md) for this requirement.

## 설계 기록 · 적층 순서와 미러링 연결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T23` → [검증 gap](V-tsv-T23.md)

## 판정할 조건

모든 적층 경계의 좌표 변환 후 신호·전원·접지 연결이 양단 넷리스트와 일치하고 단락·단선이 없어야 한다.

## 출처

HBF07.p018.b04.s01 · HBF_TEST.L34.1

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 18

## 구현 기준선

`unknown` · 다이 바깥쪽 범프맵과 내부 TSV 선번표를 구분해야 한다.

- [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)

## 추적

[시험·증거·보류 사유](V-tsv-T23.md) → [package · 별도 판정](PNR-package.md)

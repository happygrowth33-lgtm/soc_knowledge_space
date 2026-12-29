# Allow enough time to recover from read disturb

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`IP-nand-N43` · [Guide](../guide.md) · [Design status](../../index.html)

Keep a safety margin between the warning threshold and the measured disturbance limit.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N43)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N43 → [V-nand-N43](V-nand-N43.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N43.md) for this requirement.

## 설계 기록 · 읽기 교란 한계와 리프레시 여유

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N43` → [검증 gap](V-nand-N43.md)

## 판정할 조건

제품별 교란 허용 횟수에 도달하기 전에 정상 및 혼잡 부하에서 리프레시가 완료돼야 한다.

## 출처

HBF07.p106.t01.r02 · HBF07.p118.b06.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106, 118

## 구현 기준선

`partial` · 카운터는 있다. 공급사 교란 곡선과 최악 부하 여유가 필요하다.

- [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)

## 추적

[시험·증거·보류 사유](V-nand-N43.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-LIFE-01](IP-NAND-LIFE-01.md)

# Measure bandwidth after the stack warms up

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`V-NAND-LIFE-03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Run error correction, refresh and retries together. Record temperature, power and useful throughput before and after the temperature settles.

**Original review note** · We need package thermal resistance, cooling conditions and a minimum sustained transfer rate.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [IP-NAND-LIFE-03](IP-NAND-LIFE-03.md) → V-NAND-LIFE-03

## Source and evidence

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/)

Integration test · [Device lifetime](SS-LIFE.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[package](PNR-package.md) · External review

## 설계 기록 · 열 평형과 지속 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [NAND-LIFE-03](IP-NAND-LIFE-03.md) → V-NAND-LIFE-03

**신규 검증 · 차단**

패키지 열저항·냉각 조건과 지속 성능 합격선이 필요하다.

## 시험과 합격 기준

ECC·리프레시·재시도를 켜고 임계값 상하를 왕복한다. 제한→복귀와 센서 오류 시 보호를 확인하며 열 평형에 도달하지 않으면 지속값을 승인하지 않는다.

## 기존 시험을 조사할 출발점

[need/heat](V-hbf-heat.md) · [need/cattrip](V-hbf-cattrip.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_mgt · not_run](PNR-hbf_mgt.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)

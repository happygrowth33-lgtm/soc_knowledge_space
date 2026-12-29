# Give firmware a clear health report

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`V-NAND-LIFE-04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Read the geometry, selected speed and error counters after each reset. Clear only serviced interrupt bits and preserve the separate temperature history.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [IP-NAND-LIFE-04](IP-NAND-LIFE-04.md) → V-NAND-LIFE-04

## Source and evidence

[HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [Device lifetime](SS-LIFE.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · FW 기동과 유지보수 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [NAND-LIFE-04](IP-NAND-LIFE-04.md) → V-NAND-LIFE-04

**신규 검증 · 시험 예정**

프로파일 ID는 관리 메타데이터이며 새 MMIO 주소가 아니다.

## 시험과 합격 기준

부착·복구·리셋마다 레지스터를 재조회한다. ISTAT 처리 비트만 W1C로 지우고 TMON.CES의 W0C 이력을 별도 보존한다.

## 기존 시험을 조사할 출발점

[need/irq](V-hbf-irq.md) · [need/admin_log](V-hbf-admin_log.md) · [nand/N38](V-nand-N38.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

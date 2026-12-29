# Check the supported speed grades

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`V-NAND-BW-04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Verify the advertised stack height and link speed for each grade. The three peak targets are 384, 1,536 and 3,072 GB/s per stack.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [IP-NAND-BW-04](IP-NAND-BW-04.md) → V-NAND-BW-04

## Source and evidence

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Integration test · [NAND bandwidth](SS-SUPPLY.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)

## 설계 기록 · 속도 등급과 스택 구성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [NAND-BW-04](IP-NAND-BW-04.md) → V-NAND-BW-04

**신규 검증 · 시험 예정**

최대치와 장치별 지원 광고를 구분한다.

## 시험과 합격 기준

각 지원 등급을 읽고 유효·무효 요청을 교차한다. 미지원 조합을 성공으로 보고하지 않고 실효 속도와 구성 결과를 기록한다.

## 기존 시험을 조사할 출발점

[need/grades](V-hbf-grades.md) · [need/geometry](V-hbf-geometry.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_mgt · not_run](PNR-hbf_mgt.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)

[상태 해석](../method.md)

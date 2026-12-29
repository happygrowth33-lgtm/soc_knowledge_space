# Tell firmware what to do after a read error

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`V-NAND-ECC-04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Distinguish a corrected read, a request to retry and lost data. Check that firmware treats read and write code 0x4 differently.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ECC-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [IP-NAND-ECC-04](IP-NAND-ECC-04.md) → V-NAND-ECC-04

## Source and evidence

[HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60)

Integration test · [Read recovery](SS-MARGIN.md)

### Physical targets

[hbf_rd_port](PNR-hbf_rd_port.md) · Not run (previously block accepted)<br>[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[software](PNR-software.md) · Not applicable

## 설계 기록 · 오류 경계와 FW 반환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [NAND-ECC-04](IP-NAND-ECC-04.md) → V-NAND-ECC-04

**신규 검증 · 시험 예정**

호스트와 장치 재시도 모드를 따로 시험한다.

## 시험과 합격 기준

최종 단계 전후의 오류를 주입하고 읽기 0x4와 쓰기 0x4를 각각 디코딩한다. FW가 잘못된 값을 연산에 전달하면 실패다.

## 기존 시험을 조사할 출발점

[nand/N29](V-nand-N29.md) · [nand/N31](V-nand-N31.md) · [need/read_status](V-hbf-read_status.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_rd_port · not_run](PNR-hbf_rd_port.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

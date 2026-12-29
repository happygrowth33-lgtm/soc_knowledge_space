# Tell firmware what to do after a read error

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`IP-NAND-ECC-04` · [Guide](../guide.md) · [Design status](../../index.html)

Distinguish a corrected read, a request to retry and lost data. Check that firmware treats read and write code 0x4 differently.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ECC-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → IP-NAND-ECC-04 → [V-NAND-ECC-04](V-NAND-ECC-04.md)

Physical design · [hbf_rd_port](PNR-hbf_rd_port.md) · [hbf_mgt](PNR-hbf_mgt.md) · [software](PNR-software.md)

## Source and acceptance

[HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60)

Review the [subsystem test](SS-MARGIN.md) and [Test planned](V-NAND-ECC-04.md) for this requirement.

## 설계 기록 · 오류 경계와 FW 반환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → NAND-ECC-04 → [시험 예정](V-NAND-ECC-04.md)

**신규 설계 조건 · 검토 초안**

정정 경고, 추가 판독 필요, 복구 불가를 구분한다. 요청자·페이지·단계·경보를 기록하고 복구 불가 데이터를 사용하지 않는다.

## 근거와 적용 판본

[HBF p.41](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [HBF p.60](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[nand/N29](IP-nand-N29.md) · [nand/N31](IP-nand-N31.md) · [need/read_status](IP-hbf-read_status.md)

검토할 코드 · [rtl/hbf/hbf_rd_port.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_rd_port.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [RDCFG](../fw/registers.md#rdcfg) · [ISTAT](../fw/registers.md#istat) · [NERR](../fw/registers.md#nerr)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ECC-04.md) → [hbf_rd_port · not_run](PNR-hbf_rd_port.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md)

# Overlap reads across independent planes

`V-NAND-BW-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Stall one logical unit. Check that another unit can make progress while shared buses, buffers and busy planes have only one owner.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [IP-NAND-BW-02](IP-NAND-BW-02.md) → V-NAND-BW-02

## Source and evidence

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Integration test · [NAND bandwidth](SS-SUPPLY.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed

## 설계 기록 · 다중 플레인·LUN 중첩

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [NAND-BW-02](IP-NAND-BW-02.md) → V-NAND-BW-02

**신규 검증 · 시험 예정**

플레인 수만으로 독립 동작을 가정할 수 없다.

## 시험과 합격 기준

한 LUN을 정지시키고 독립·종속 주소를 혼합한다. 중복 명령 0건, 독립 경로 진행, 회복 후 응답 일치를 확인한다.

## 기존 시험을 조사할 출발점

[nand/N03](V-nand-N03.md) · [nand/N05](V-nand-N05.md) · [nand/N06](V-nand-N06.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md)

[상태 해석](../method.md)

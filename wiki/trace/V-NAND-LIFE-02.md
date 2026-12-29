# Preserve the map through power loss

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`V-NAND-LIFE-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Interrupt the move before each commit point. Reboot with one complete mapping and verify that firmware receives the last-spare warning.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [IP-NAND-LIFE-02](IP-NAND-LIFE-02.md) → V-NAND-LIFE-02

## Source and evidence

[HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [Device lifetime](SS-LIFE.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[hbf_blk](PNR-hbf_blk.md) · Not run (previously block accepted)<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Not run (previously block accepted) · review needed

## 설계 기록 · FTL 원자성·퇴역·예비 소진

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → [NAND-LIFE-02](IP-NAND-LIFE-02.md) → V-NAND-LIFE-02

**신규 검증 · 시험 예정**

시뮬레이션과 실물 전원 차단을 구분한다.

## 시험과 합격 기준

데이터 기록·표 갱신·이전 블록 반환 직전에 전원을 차단한다. 중복 소유·미완료 데이터 노출 0건과 마지막 예비 경보를 확인한다.

## 기존 시험을 조사할 출발점

[nand/N15](V-nand-N15.md) · [nand/N24](V-nand-N24.md) · [nand/N35](V-nand-N35.md) · [nand/N36](V-nand-N36.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_boot · not_run](PNR-hbf_boot.md) / [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md)

[상태 해석](../method.md)

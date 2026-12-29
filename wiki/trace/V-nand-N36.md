# Warn when only one spare block remains

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`V-nand-N36` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drive the spare count through the threshold and check the host notification and recovery path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N36)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N36](IP-nand-N36.md) → V-nand-N36

## Source and evidence

[hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 마지막 예비 블록 경보

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N36](IP-nand-N36.md) → V-nand-N36

**검증 기준선 · gap**

기존 문장은 경보의 시험 강도가 부족하다.

동시 실패에서 마지막 예비 소진 시각과 이벤트·인터럽트·실제 용량 감소 순서를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

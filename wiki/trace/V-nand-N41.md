# Publish the retention limit after power loss

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`V-nand-N41` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Document the tested storage time and temperature the device can tolerate without power.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N41)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N41](IP-nand-N41.md) → V-nand-N41

## Source and evidence

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 전원 차단 후 보존 한계 고지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N41](IP-nand-N41.md) → V-nand-N41

**검증 기준선 · gap**

전원 인가 24시간을 전원 차단 보장으로 사용하지 않는다.

공급사 한계 전후에 전원을 복구하고 이미지 무결성 및 재적재 동작을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)

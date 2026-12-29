# Recover from a self-test that stops responding

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`IP-sys-S21` · [Guide](../guide.md) · [Design status](../../index.html)

Force a timeout, report the fault and verify that the channel can return to service safely.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S21)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S21 → [V-sys-S21](V-sys-S21.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.104](../../raw/hbf.pdf#page=104) · [HBF 0.7.0 p.105](../../raw/hbf.pdf#page=105)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S21.md) for this requirement.

## 설계 기록 · 자가시험 무응답 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S21` → [검증 gap](V-sys-S21.md)

## 판정할 조건

tBIST_MAX 초과 시 호스트가 중단·리셋 절차를 수행하며 재기동 후 정상 운용 모드로 복귀해야 한다.

## 출처

HBF07.p104.b08.s01 · HBF07.p105.b01.s01 · HBF07.p100.t01.r18

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 100, 104, 105

## 구현 기준선

`absent` · tBIST_MAX와 상태 인코딩은 공급사 확정이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S21.md) → [missing · 별도 판정](PNR-missing.md)

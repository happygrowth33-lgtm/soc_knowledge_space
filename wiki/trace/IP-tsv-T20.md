# Run a self-repair request

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`IP-tsv-T20` · [Guide](../guide.md) · [Design status](../../index.html)

Issue SELF_REP and check the selected channel, operation state and completion response.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T20)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T20 → [V-tsv-T20](V-tsv-T20.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T20.md) for this requirement.

## 설계 기록 · SELF_REP 수리 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T20` → [검증 gap](V-tsv-T20.md)

## 판정할 조건

0x1A 명령이 선택한 채널에만 TSV 자가 수리를 수행하며 정상 트래픽과 충돌하지 않아야 한다.

## 출처

HBF07.p100.t01.r05 · HBF07.p019.b17.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19, 100

## 구현 기준선

`absent` · 실제 IEEE 1500 명령 처리기가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T20.md) → [missing · 별도 판정](PNR-missing.md)

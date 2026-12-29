# Run a self-repair request

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`V-tsv-T20` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Issue SELF_REP and check the selected channel, operation state and completion response.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T20)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T20](IP-tsv-T20.md) → V-tsv-T20

## Source and evidence

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · SELF_REP 수리 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T20](IP-tsv-T20.md) → V-tsv-T20

**검증 기준선 · gap**

실제 IEEE 1500 명령 처리기가 필요하다.

단일·복수 채널 선택과 동작 중 재요청을 넣어 수리 대상을 검증한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

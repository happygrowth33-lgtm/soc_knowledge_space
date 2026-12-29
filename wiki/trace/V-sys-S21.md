# Recover from a self-test that stops responding

**Micro Architecture Planning** · [MA-BIST · Self-test sequencer](../microarchitecture/MA-BIST.md)

`V-sys-S21` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Force a timeout, report the fault and verify that the channel can return to service safely.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S21)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S21](IP-sys-S21.md) → V-sys-S21

## Source and evidence

[HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.104](../../raw/hbf.pdf#page=104) · [HBF 0.7.0 p.105](../../raw/hbf.pdf#page=105)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 자가시험 무응답 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S21](IP-sys-S21.md) → V-sys-S21

**검증 기준선 · gap**

tBIST_MAX와 상태 인코딩은 공급사 확정이 필요하다.

상태 응답 누락과 중간 전원 차단 후 정상 이미지 선택 및 후속 I/O를 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

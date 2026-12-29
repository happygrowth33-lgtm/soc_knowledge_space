# Check optional parity testing under load

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-PARITY` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Enable and disable the test, inject a fault and try an unsupported partner. Compare counters and make sure normal traffic stays intact.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-PARITY)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-PARITY](IP-UCIE-PARITY.md) → V-UCIE-PARITY

## Source and evidence

[UCIe 3.0 §3.9 · PDF p.95](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.9 · PDF p.488](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.10 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.11 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.12 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.13 · PDF p.489](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed

## 설계 기록 · 실시간 패리티 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-PARITY](IP-UCIE-PARITY.md) → V-UCIE-PARITY

**신규 검증 · 조건부**

현재 내부 어댑터의 미지원 기능이다.

## 시험과 합격 기준

시험 켜기·끄기·상대 거절·오류 주입을 각각 실행하고 카운터와 유효 데이터의 일치를 확인한다.

## 기존 시험을 조사할 출발점

[need/admin_ucie](V-hbf-admin_ucie.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

[상태 해석](../method.md)

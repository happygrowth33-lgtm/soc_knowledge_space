# Replay each flit once, even at rollover

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-REPLAY` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise 254 → 255 → 1, late acknowledgements and a full retry buffer. The sender must keep every unacknowledged flit until it is safe to reuse its slot.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-REPLAY)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-REPLAY](IP-UCIE-REPLAY.md) → V-UCIE-REPLAY

## Source and evidence

[UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed

## 설계 기록 · ACK·NAK와 순번 순환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-REPLAY](IP-UCIE-REPLAY.md) → V-UCIE-REPLAY

**신규 검증 · 시험 예정**

구현의 버퍼 한도를 규격 전체의 고정 깊이로 해석하지 않는다.

## 시험과 합격 기준

254→255→1 순환, 지연 ACK, NAK, 버퍼 포화와 반복 중 재훈련을 섞는다. 미확인 슬롯 덮어쓰기와 순서 역전은 0건이다.

## 기존 시험을 조사할 출발점

[ucie/999_2](V-ucie-999_2.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

[상태 해석](../method.md)

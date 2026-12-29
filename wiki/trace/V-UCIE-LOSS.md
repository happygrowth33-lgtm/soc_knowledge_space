# Catch a missing or duplicated flit

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-LOSS` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drop or duplicate a complete flit without a PHY warning. The earlier test delivered incorrect data in all 20 trials of each fault. Define how both ends detect and report it.

**Original review note** · With no error signal from the partner, plain mode delivered bad data in all 20 drop trials and all 20 duplicate trials.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-LOSS)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-LOSS](IP-UCIE-LOSS.md) → V-UCIE-LOSS

## Source and evidence

[UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review

## 설계 기록 · 무표시 유실·중복의 처리 계약

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-LOSS](IP-UCIE-LOSS.md) → V-UCIE-LOSS

**신규 검증 · 차단**

일반 모드 무표시 결함 진단에서 유실과 중복 각각 20/20 오인도가 관찰됐다. 프로젝트의 추가 무결성 목표다.

## 시험과 합격 기준

오류 표시 유무와 일반·전용 모드를 교차하고 원본 스트림과 FDI 완료를 대조한다. 오인도 0건 또는 거래 폐기와 명시적 오류가 필요하다.

## 기존 시험을 조사할 출발점

[ucie/999_2](V-ucie-999_2.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)

[상태 해석](../method.md)

# Keep one link independent of the next

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`V-UCIE-TOP` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Assign one x64 module and one FDI/RDI pair to each HBF channel. Reset any one of the 16 channels and check the other 15 keep working.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-TOP)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-TOP](IP-UCIE-TOP.md) → V-UCIE-TOP

## Source and evidence

[UCIe 3.0 §1.0 · PDF p.38](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.2 · PDF p.43](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.3 · PDF p.43](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.4 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2.1 · PDF p.44](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.4 · PDF p.49](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.5 · PDF p.50](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.0 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [AXI streaming](SS-STREAM.md)

### Physical targets

[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)<br>[system](PNR-system.md) · External review

## 설계 기록 · 단일 모듈과 채널 독립성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-TOP](IP-UCIE-TOP.md) → V-UCIE-TOP

**신규 검증 · 시험 예정**

단일 모듈은 HBF 선택이다. 멀티모듈과 리타이머는 별도 범위다.

## 시험과 합격 기준

16채널에서 한 채널씩 지연·리셋한다. 정상 채널의 거래가 계속되고 응답 교차가 0건인지 확인한다.

## 기존 시험을 조사할 출발점

[need/channels](V-hbf-channels.md) · [ucie/1064](V-ucie-1064.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md)

[상태 해석](../method.md)

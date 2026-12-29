# Match each sideband reply to its request

**Micro Architecture Planning** · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`V-UCIE-SBREG` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check addresses, access width and response codes. At offset 0x8004, wait for busy to clear before sending another request through 0x8010.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBREG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [IP-UCIE-SBREG](IP-UCIE-SBREG.md) → V-UCIE-SBREG

## Source and evidence

[UCIe 3.0 §7.1.1 · PDF p.269](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Integration test · [Sideband traffic](SS-SB.md)

### Physical targets

[hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted)<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## 설계 기록 · 사이드밴드 레지스터 요청

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [UCIE-SBREG](IP-UCIE-SBREG.md) → V-UCIE-SBREG

**신규 검증 · 시험 예정**

주소는 프로젝트 채널 기준 상대값이다. FW flash_reg는 32비트 경로다.

## 시험과 합격 기준

FW에서 0x8010 요청과 0x8004 상태, 0x8008·0x800C 데이터를 대조한다. 비정렬·미지원·지연 완료와 재시도를 검증한다.

## 기존 시험을 조사할 출발점

[need/sideband](V-hbf-sideband.md) · [need/mmio](V-hbf-mmio.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_sbreg · not_run](PNR-hbf_sbreg.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) / [npu_link_host · not_run](PNR-npu_link_host.md)

[상태 해석](../method.md)

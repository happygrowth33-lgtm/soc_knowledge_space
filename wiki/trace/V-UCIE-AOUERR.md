# Agree on the HBF error message

`V-UCIE-AOUERR` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm the encoding with the other endpoint before assigning a reserved code. Each failed transaction must close exactly once.

**Review note** · Appendix D of AoU 0.8 leaves the separate Error encoding unclear. Confirm the encoding before implementing it.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AOUERR)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [IP-UCIE-AOUERR](IP-UCIE-AOUERR.md) → V-UCIE-AOUERR

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## 설계 기록 · AoU 오류 메시지 책임

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → [UCIE-AOUERR](IP-UCIE-AOUERR.md) → V-UCIE-AOUERR

**신규 검증 · 차단**

AoU 0.8 부록 D에서 독립 Error 인코딩을 확인하지 못했다.

## 시험과 합격 기준

상대방과 합의한 오류 벡터로 정상 응답과 오류 경로가 분리되고 거래가 한 번만 종료되는지 확인한다.

## 기존 시험을 조사할 출발점

[ucie/3366.5](V-ucie-3366.5.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) / [missing · unallocated](PNR-missing.md)

[상태 해석](../method.md)

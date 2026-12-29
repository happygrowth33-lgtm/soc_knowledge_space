# Save the cause before clearing an interrupt

`V-UCIE-LOG` · [Guide](../guide.md) · [Design status](../../index.html)

Capture the channel, timestamp, header and PHY error details. Check simultaneous interrupts, masked events and counter rollover.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-LOG)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-LOG](IP-UCIE-LOG.md) → V-UCIE-LOG

Physical design · [npu_link_host](PNR-npu_link_host.md) · [software](PNR-software.md)

## 설계 기록 · 오류 분류·원인 보존과 IRQ

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-LOG](IP-UCIE-LOG.md) → V-UCIE-LOG

**신규 검증 · 시험 예정**

표준 상태와 HBF 로그의 대응 범위는 별도 검토한다.

## 시험과 합격 기준

복수 오류·마스크·카운터 순환·재기동을 주입하고 누락·중복 IRQ와 기록 유실 상태를 비교한다. MMIO 영역별 지우기 규칙을 적용한다.

## 기존 시험을 조사할 출발점

[need/admin_ucie](V-hbf-admin_ucie.md) · [need/irq](V-hbf-irq.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

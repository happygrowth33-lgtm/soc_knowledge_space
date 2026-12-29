# Distinguish throttling from emergency shutdown

`V-UCIE-POWER` · [Guide](../guide.md) · [Design status](../../index.html)

If enabled, trigger each response and check how firmware records, limits and restores traffic during a thermal event.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-POWER)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-POWER](IP-UCIE-POWER.md) → V-UCIE-POWER

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [optional](PNR-optional.md)

## 설계 기록 · 고속 제한과 비상 종료 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-POWER](IP-UCIE-POWER.md) → V-UCIE-POWER

**신규 검증 · 조건부**

UCIe 관리 능력 지원 선언과 제품 열 정책이 필요하다.

## 시험과 합격 기준

과열·센서 고장·중복 알림에서 제한·정지·로그 순서를 확인한다. 보호 중 잘못된 정상 완료가 없어야 한다.

## 기존 시험을 조사할 출발점

[need/heat](V-hbf-heat.md) · [need/cattrip](V-hbf-cattrip.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_mgt · not_run](PNR-hbf_mgt.md) / [optional · unallocated](PNR-optional.md)

[상태 해석](../method.md)

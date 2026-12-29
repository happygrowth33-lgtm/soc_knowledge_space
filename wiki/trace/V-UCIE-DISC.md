# Find out what the link actually supports

`V-UCIE-DISC` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the reported link capability with the format both ends selected. Confirm how firmware reaches the standard registers from the local address map.

**Review note** · Map the project registers to the standard Link Capability fields.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-DISC)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [IP-UCIE-DISC](IP-UCIE-DISC.md) → V-UCIE-DISC

Physical design · [npu_link_host](PNR-npu_link_host.md) · [software](PNR-software.md)

## 설계 기록 · Streaming 소프트웨어 발견 경로

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → [UCIE-DISC](IP-UCIE-DISC.md) → V-UCIE-DISC

**신규 검증 · 차단**

프로젝트 전용 CSR과 표준 Link Capability의 대응표가 필요하다.

## 시험과 합격 기준

발견 경로별 읽기 결과를 비교한다. 지원하지 않는 레지스터를 0이나 1의 고정 데이터만으로 성공 처리하지 않는다.

## 기존 시험을 조사할 출발점

[ucie/1012](V-ucie-1012.md) · [ucie/995](V-ucie-995.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)

[상태 해석](../method.md)

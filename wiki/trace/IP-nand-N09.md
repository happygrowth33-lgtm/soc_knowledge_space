# Isolate a plane that stops responding

`IP-nand-N09` · [Guide](../guide.md) · [Design status](../../index.html)

Report the timeout, keep healthy planes working and verify recovery before using the plane again.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N09)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → IP-nand-N09 → [V-nand-N09](V-nand-N09.md)

Physical design · [hbf_cmd](PNR-hbf_cmd.md) · [media](PNR-media.md)

## 설계 기록 · 무응답 플레인 격리와 복귀

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → `nand/N09` → [검증 gap](V-nand-N09.md)

## 판정할 조건

일반 서비스 중 하나의 플레인이 응답하지 않아도 승인된 타임아웃 안에 해당 요청만 명시적으로 종료하고 다른 플레인은 진행해야 한다.

## 출처

docs/design/hbf_die.md:77 · HBF07.p019.b10.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`partial` · 부팅 시 지연 검사는 있다. 일반 명령별 제한 시간과 격리 정책을 정해야 한다.

- [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)
- [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

## 추적

[시험·증거·보류 사유](V-nand-N09.md) → [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md)

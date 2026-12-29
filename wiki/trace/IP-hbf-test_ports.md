# Control access to the manufacturing test ports

`IP-hbf-test_ports` · [Guide](../guide.md) · [Design status](../../index.html)

Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/test_ports)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-hbf-test_ports → [V-hbf-test_ports](V-hbf-test_ports.md)

Physical design · [optional](PNR-optional.md)

## 설계 기록 · IEEE 1500과 직접 접근 시험 포트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `need/test_ports` → [검증 deferred](V-hbf-test_ports.md)

## 판정할 조건

적용 제품에서 IEEE 1500과 직접 접근의 핀·명령·채널 선택·잠금·리셋 및 타이밍을 시험하고 미채택 항목은 승인받는다.

## 출처

ontology/hbf_requirements.toml:305

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 16, 20, 21, 22, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 106

## 구현 기준선

`deferred` · 제조 시험 인터페이스는 채택 보류 상태다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-hbf-test_ports.md) → [optional · 별도 판정](PNR-optional.md)

## FW 레지스터

[LOCKOUT](../fw/registers.md#lockout)

## 관련 신규 조건

[UCIE-PHYTEST](IP-UCIE-PHYTEST.md)

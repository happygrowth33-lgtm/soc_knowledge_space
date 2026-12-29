# Control access to the manufacturing test ports

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`IP-hbf-test_ports` · [Guide](../guide.md) · [Design status](../../index.html)

Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/test_ports)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-hbf-test_ports → [V-hbf-test_ports](V-hbf-test_ports.md)

Physical design · [optional](PNR-optional.md)

## Source and acceptance

[hbf_requirements.toml L305](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L305) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.22](../../raw/hbf.pdf#page=22) · [HBF 0.7.0 p.86](../../raw/hbf.pdf#page=86) · [HBF 0.7.0 p.87](../../raw/hbf.pdf#page=87) · [HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) · [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89) · [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.91](../../raw/hbf.pdf#page=91) · [HBF 0.7.0 p.92](../../raw/hbf.pdf#page=92) · [HBF 0.7.0 p.93](../../raw/hbf.pdf#page=93) · [HBF 0.7.0 p.94](../../raw/hbf.pdf#page=94) · [HBF 0.7.0 p.95](../../raw/hbf.pdf#page=95) · [HBF 0.7.0 p.96](../../raw/hbf.pdf#page=96) · [HBF 0.7.0 p.97](../../raw/hbf.pdf#page=97) · [HBF 0.7.0 p.98](../../raw/hbf.pdf#page=98) · [HBF 0.7.0 p.99](../../raw/hbf.pdf#page=99) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.101](../../raw/hbf.pdf#page=101) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-TEST.md) and [Deferred](V-hbf-test_ports.md) for this requirement.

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

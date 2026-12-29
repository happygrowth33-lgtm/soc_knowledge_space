# Update device firmware safely

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`IP-hbf-firmware` · [Guide](../guide.md) · [Design status](../../index.html)

If downloads are supported, check image transfer, activation and recovery after an interruption. Record the product’s support decision.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/firmware)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-hbf-firmware → [V-hbf-firmware](V-hbf-firmware.md)

Physical design · [optional](PNR-optional.md)

## Source and acceptance

[hbf_requirements.toml L311](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L311) · [HBF 0.7.0 p.101](../../raw/hbf.pdf#page=101) · [HBF 0.7.0 p.102](../../raw/hbf.pdf#page=102) · [HBF 0.7.0 p.103](../../raw/hbf.pdf#page=103)

Review the [subsystem test](SS-TEST.md) and [Deferred](V-hbf-firmware.md) for this requirement.

## 설계 기록 · 펌웨어 다운로드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `need/firmware` → [검증 deferred](V-hbf-firmware.md)

## 판정할 조건

지원 시 전송·무결성·활성화와 실패 복구를 확인한다. 미지원 시 기능 표기와 승인된 범위 제외 근거가 필요하다.

## 출처

ontology/hbf_requirements.toml:311

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 101, 102, 103

## 구현 기준선

`deferred` · 현재 베이스 다이 제어는 하드웨어로 구성한다. 펌웨어 다운로드는 보류했다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-hbf-firmware.md) → [optional · 별도 판정](PNR-optional.md)

# Activate only a verified firmware image

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`IP-sys-S22` · [Guide](../guide.md) · [Design status](../../index.html)

Check image validation and recovery when an update fails or power is interrupted.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S22)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S22 → [V-sys-S22](V-sys-S22.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.103](../../raw/hbf.pdf#page=103)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S22.md) for this requirement.

## 설계 기록 · 검증되지 않은 펌웨어의 활성화 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S22` → [검증 gap](V-sys-S22.md)

## 판정할 조건

펌웨어 다운로드를 채택하면 손상·미확인 이미지나 전송 중단이 정상 이미지를 덮어쓰지 않아야 한다.

## 출처

HBF07.p103.b04.s01 · HBF07.p103.b03.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 103

## 구현 기준선

`absent` · 현재 설계는 다운로드를 보류했다. 적용 여부와 복구 정책을 먼저 결정해야 한다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S22.md) → [missing · 별도 판정](PNR-missing.md)

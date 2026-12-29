# Protect model data when power is removed

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`IP-sys-S24` · [Guide](../guide.md) · [Design status](../../index.html)

Check the selected persistence and erase policy before the host can read from the device again.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S24)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S24 → [V-sys-S24](V-sys-S24.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S24.md) for this requirement.

## 설계 기록 · 전원 차단 후 모델 데이터 보호

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S24` → [검증 gap](V-sys-S24.md)

## 판정할 조건

제품의 잔류 데이터 보호 방식을 명시하고 폐기·반품·재할당 전에 이전 모델과 사용자 데이터가 허용되지 않은 경로에 남지 않아야 한다.

## 출처

HBF07.p124.b01.s01 · HBF07.p124.b01.s04

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 124

## 구현 기준선

`unknown` · 보호 기능의 제품별 적용 여부와 위협 모델이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S24.md) → [missing · 별도 판정](PNR-missing.md)

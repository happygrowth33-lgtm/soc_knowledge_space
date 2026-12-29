# Enforce the production debug policy

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md)

`IP-sys-S23` · [Guide](../guide.md) · [Design status](../../index.html)

Check that a device leaving manufacturing exposes only the debug functions allowed for its lifecycle state.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S23)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-sys-S23 → [V-sys-S23](V-sys-S23.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Review the [subsystem test](SS-TEST.md) and [Needs evidence](V-sys-S23.md) for this requirement.

## 설계 기록 · 출하 후 디버그 권한 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `sys/S23` → [검증 gap](V-sys-S23.md)

## 판정할 조건

양산·고객·반품 상태의 허가표에서 금지한 DA·스캔·진단 접근은 민감 데이터를 노출하지 않아야 한다.

## 출처

HBF07.p124.b01.s01 · HBF07.p088.b07.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 88, 124

## 구현 기준선

`unknown` · 제품별 수명주기 권한 정책이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S23.md) → [missing · 별도 판정](PNR-missing.md)

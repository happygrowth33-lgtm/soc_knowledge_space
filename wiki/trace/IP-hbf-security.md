# Apply the selected data protection features

`IP-hbf-security` · [Guide](../guide.md) · [Design status](../../index.html)

Check access to keys, startup erase and completion reporting for the features selected for this product.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/security)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → IP-hbf-security → [V-hbf-security](V-hbf-security.md)

Physical design · [optional](PNR-optional.md)

## 설계 기록 · 암호화와 기동 시 소거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → `need/security` → [검증 deferred](V-hbf-security.md)

## 판정할 조건

채택한 보안 기능의 활성화·키 접근 통제·초기화와 부팅 시 삭제의 완료 조건을 확인한다. 미채택은 별도 승인한다.

## 출처

ontology/hbf_requirements.toml:317

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 124

## 구현 기준선

`deferred` · 선택 기능인 암호화와 기동 소거는 보류했다. 관리 명령 Secure Erase는 별도다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-hbf-security.md) → [optional · 별도 판정](PNR-optional.md)

# Apply the selected data protection features

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`V-hbf-security` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check access to keys, startup erase and completion reporting for the features selected for this product.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/security)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-hbf-security](IP-hbf-security.md) → V-hbf-security

## Source and evidence

[hbf_requirements.toml L317](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L317) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[optional](PNR-optional.md) · Separate scope

## 설계 기록 · 암호화와 기동 시 소거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [need/security](IP-hbf-security.md) → V-hbf-security

**검증 기준선 · deferred**

미채택 옵션 · 선택 기능인 암호화와 기동 소거는 보류했다. 관리 명령 Secure Erase는 별도다.

채택한 보안 기능의 활성화·키 접근 통제·초기화와 부팅 시 삭제의 완료 조건을 확인한다. 미채택은 별도 승인한다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[optional · 별도 판정](PNR-optional.md)

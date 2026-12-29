# Update device firmware safely

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`V-hbf-firmware` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

If downloads are supported, check image transfer, activation and recovery after an interruption. Record the product’s support decision.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/firmware)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-hbf-firmware](IP-hbf-firmware.md) → V-hbf-firmware

## Source and evidence

[hbf_requirements.toml L311](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L311) · [HBF 0.7.0 p.101](../../raw/hbf.pdf#page=101) · [HBF 0.7.0 p.102](../../raw/hbf.pdf#page=102) · [HBF 0.7.0 p.103](../../raw/hbf.pdf#page=103)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[optional](PNR-optional.md) · Separate scope

## 설계 기록 · 펌웨어 다운로드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [need/firmware](IP-hbf-firmware.md) → V-hbf-firmware

**검증 기준선 · deferred**

미채택 옵션 · 현재 베이스 다이 제어는 하드웨어로 구성한다. 펌웨어 다운로드는 보류했다.

지원 시 전송·무결성·활성화와 실패 복구를 확인한다. 미지원 시 기능 표기와 승인된 범위 제외 근거가 필요하다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[optional · 별도 판정](PNR-optional.md)

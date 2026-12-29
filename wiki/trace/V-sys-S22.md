# Activate only a verified firmware image

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`V-sys-S22` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check image validation and recovery when an update fails or power is interrupted.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S22)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S22](IP-sys-S22.md) → V-sys-S22

## Source and evidence

[HBF 0.7.0 p.103](../../raw/hbf.pdf#page=103)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 검증되지 않은 펌웨어의 활성화 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S22](IP-sys-S22.md) → V-sys-S22

**검증 기준선 · gap**

현재 설계는 다운로드를 보류했다. 적용 여부와 복구 정책을 먼저 결정해야 한다.

유효·절단·순서 오류 이미지와 커밋 전후 리셋에서 기동 이미지 및 상태를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

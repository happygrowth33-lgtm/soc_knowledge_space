# Protect model data when power is removed

**Micro Architecture Planning** · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`V-sys-S24` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the selected persistence and erase policy before the host can read from the device again.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S24)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S24](IP-sys-S24.md) → V-sys-S24

## Source and evidence

[HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 전원 차단 후 모델 데이터 보호

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S24](IP-sys-S24.md) → V-sys-S24

**검증 기준선 · gap**

보호 기능의 제품별 적용 여부와 위협 모델이 필요하다.

현장 반품 절차에서 교체 블록·예비 영역·버퍼를 포함한 삭제 및 접근 통제 기록을 검증한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

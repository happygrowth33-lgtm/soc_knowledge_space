# Carry errors back from all 64 channels

`V-sys-S35` · [Guide](../guide.md) · [Design status](../../index.html)

Inject a fault on each channel and verify that the host receives the right source, address and status.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S35)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S35](IP-sys-S35.md) → V-sys-S35

Physical design · [system](PNR-system.md)

## 설계 기록 · 64개 채널 전체의 데이터 오류 전파

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S35](IP-sys-S35.md) → V-sys-S35

**검증 기준선 · gap**

정상 통합 실행과 일부 결함 주입만으로 전 채널 오류 전파는 판정할 수 없다.

두 축소 모델에 대해 모든 채널에 순차 주입하고 스텝 재시도 결과와 기준 출력을 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)

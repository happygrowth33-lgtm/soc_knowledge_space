# Select one channel through the IEEE 1500 port

**Micro Architecture Planning** · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`V-sys-S15` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise each instruction and verify that only the addressed channel responds.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S15)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S15](IP-sys-S15.md) → V-sys-S15

## Source and evidence

[hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · IEEE 1500 명령 선택과 채널 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S15](IP-sys-S15.md) → V-sys-S15

**검증 기준선 · gap**

내부 설계안에만 있다. 실제 테스트 포트는 미채택 상태다.

전 명령과 예약 코드, WRST_n 및 링크 클록 정지 조건에서 캡처·시프트·갱신을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)

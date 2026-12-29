# Control access to the manufacturing test ports

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`V-hbf-test_ports` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration.

**Baseline · Deferred** · [Open in the dashboard](../../index.html#req/need/test_ports)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-hbf-test_ports](IP-hbf-test_ports.md) → V-hbf-test_ports

## Source and evidence

[hbf_requirements.toml L305](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L305) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.22](../../raw/hbf.pdf#page=22) · [HBF 0.7.0 p.86](../../raw/hbf.pdf#page=86) · [HBF 0.7.0 p.87](../../raw/hbf.pdf#page=87) · [HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) · [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89) · [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.91](../../raw/hbf.pdf#page=91) · [HBF 0.7.0 p.92](../../raw/hbf.pdf#page=92) · [HBF 0.7.0 p.93](../../raw/hbf.pdf#page=93) · [HBF 0.7.0 p.94](../../raw/hbf.pdf#page=94) · [HBF 0.7.0 p.95](../../raw/hbf.pdf#page=95) · [HBF 0.7.0 p.96](../../raw/hbf.pdf#page=96) · [HBF 0.7.0 p.97](../../raw/hbf.pdf#page=97) · [HBF 0.7.0 p.98](../../raw/hbf.pdf#page=98) · [HBF 0.7.0 p.99](../../raw/hbf.pdf#page=99) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.101](../../raw/hbf.pdf#page=101) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[optional](PNR-optional.md) · Separate scope

## 설계 기록 · IEEE 1500과 직접 접근 시험 포트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [need/test_ports](IP-hbf-test_ports.md) → V-hbf-test_ports

**검증 기준선 · deferred**

미채택 옵션 · 제조 시험 인터페이스는 채택 보류 상태다.

적용 제품에서 IEEE 1500과 직접 접근의 핀·명령·채널 선택·잠금·리셋 및 타이밍을 시험하고 미채택 항목은 승인받는다.

[별도 HBF RTL 검토](../lab.md) · out

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[optional · 별도 판정](PNR-optional.md)

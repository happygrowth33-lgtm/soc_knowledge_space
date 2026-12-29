# Provide enough power and ground connections

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`V-tsv-T25` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the current in power vias and the return path under simultaneous activity.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T25)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T25](IP-tsv-T25.md) → V-tsv-T25

## Source and evidence

[HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원 TSV 전류와 접지 귀환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T25](IP-tsv-T25.md) → V-tsv-T25

**검증 기준선 · gap**

신호선 수로 전원·접지 TSV 용량을 추정하지 않는다.

전 채널 동시 프로그램과 센스 스텝에서 DC·동적 전원망 및 전자이동 검토를 수행한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

# Use the correct ESD limits for each connection

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S25` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check external pins and connections between dies against the limits for their own package interfaces.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S25)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-sys-S25](IP-sys-S25.md) → V-sys-S25

## Source and evidence

[HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 외부·다이 간 범프 ESD 등급 구분

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [sys/S25](IP-sys-S25.md) → V-sys-S25

**검증 기준선 · gap**

여기서 HBM은 인체모델을 뜻한다. 고대역폭 메모리의 수치가 아니다.

범프 종류와 보호망 목록을 대조하고 각 등급별 자격 시험 후 누설·기능 이상을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

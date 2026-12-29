# Protect power bumps at the package boundary

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-sys-S26` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Confirm that the external protection network covers each required power path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S26)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-sys-S26](IP-sys-S26.md) → V-sys-S26

## Source and evidence

[HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원 범프의 외부 보호

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [sys/S26](IP-sys-S26.md) → V-sys-S26

**검증 기준선 · gap**

TSV 보호 다이오드와 수직 신호선 예비 매핑은 별개다.

회로도·BOM·조립 넷리스트·정격·보호 시험 성적서를 서로 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)

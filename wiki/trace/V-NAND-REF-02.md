# Check what a 321-layer TLC die can support

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`V-NAND-REF-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Use the published 1 Tb capacity for the SK hynix TLC die. Wait for the part number, timing and error data before configuring a device. Keep QLC settings separate.

**Original review note** · We need the exact part number, core die data sheet and measured cell distributions.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-02)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [IP-NAND-REF-02](IP-NAND-REF-02.md) → V-NAND-REF-02

## Source and evidence

[SK hynix TLC](https://news.skhynix.co.kr/mass-production-of-321-layer-nand/) · [SK hynix QLC](https://news.skhynix.co.kr/begin-supply-321-layer-qlc-nand-cssd/)

Integration test · [NAND selection](SS-PROFILE.md)

### Physical targets

[media](PNR-media.md) · External review

## 설계 기록 · SK hynix 321단 1 Tb TLC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → [NAND-REF-02](IP-NAND-REF-02.md) → V-NAND-REF-02

**신규 검증 · 차단**

부품 번호, 코어 데이터시트와 실제 셀 분포가 필요하다.

## 시험과 합격 기준

부품 ID와 셀 종류를 바꿔 잘못된 타이밍 표가 선택되지 않는지 검사한다. 미확정 항목은 비워 두고 실장 모드를 차단한다.

## 기존 시험을 조사할 출발점

[nand/N19](V-nand-N19.md) · [nand/N32](V-nand-N32.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[media · external](PNR-media.md)

[상태 해석](../method.md)

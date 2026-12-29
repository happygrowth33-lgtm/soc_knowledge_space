# Train at a speed both ends support

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`V-NAND-ONFI-02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Try up to 4,800 MT/s only on a compatible ONFI 6.0 device. For an 8-bit bus, 4.8 GB/s is the raw ceiling before overhead.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-02)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [IP-NAND-ONFI-02](IP-NAND-ONFI-02.md) → V-NAND-ONFI-02

## Source and evidence

[ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1)

Integration test · [ONFI discovery](SS-ONFI.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[missing](PNR-missing.md) · Unassigned

## 설계 기록 · ONFI 6.0 고속 모드

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [NAND-ONFI-02](IP-NAND-ONFI-02.md) → V-NAND-ONFI-02

**신규 검증 · 조건부**

ONFI 6.0 PHY와 해당 부품을 채택할 때 적용한다.

## 시험과 합격 기준

지원 조합, 미지원 조합, 훈련 실패를 넣고 성공한 모드만 사용한다. x8 단일 버스의 4.8 GB/s 원시 상한을 유효량과 구분한다.

## 기존 시험을 조사할 출발점

[nand/N20](V-nand-N20.md) · [nand/N27](V-nand-N27.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [missing · unallocated](PNR-missing.md)

[상태 해석](../method.md)

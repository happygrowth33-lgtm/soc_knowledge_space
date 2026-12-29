# Check what a 321-layer TLC die can support

**Micro Architecture Planning** · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md)

`IP-NAND-REF-02` · [Guide](../guide.md) · [Design status](../../index.html)

Use the published 1 Tb capacity for the SK hynix TLC die. Wait for the part number, timing and error data before configuring a device. Keep QLC settings separate.

**Original review note** · We need the exact part number, core die data sheet and measured cell distributions.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-REF-02)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → IP-NAND-REF-02 → [V-NAND-REF-02](V-NAND-REF-02.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[SK hynix TLC](https://news.skhynix.co.kr/mass-production-of-321-layer-nand/) · [SK hynix QLC](https://news.skhynix.co.kr/begin-supply-321-layer-qlc-nand-cssd/)

Review the [subsystem test](SS-PROFILE.md) and [Blocked](V-NAND-REF-02.md) for this requirement.

## 설계 기록 · SK hynix 321단 1 Tb TLC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-PROFILE](SS-PROFILE.md) → NAND-REF-02 → [차단](V-NAND-REF-02.md)

**신규 설계 조건 · 검토 초안**

다이 용량을 SSD 용량과 구분한다. 321단 QLC를 다른 후보로 두며 TLC의 지연·ECC·전압을 QLC에 상속하지 않는다.

## 근거와 적용 판본

[SK hynix 321단 1 Tb TLC 양산 발표](https://news.skhynix.co.kr/mass-production-of-321-layer-nand/) · [SK hynix 321단 QLC cSSD 공급 발표](https://news.skhynix.co.kr/begin-supply-321-layer-qlc-nand-cssd/)

## 기존 설계와의 관계

[nand/N19](IP-nand-N19.md) · [nand/N32](IP-nand-N32.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · NAND-REF-02

FW 관측점 · [VID](../fw/registers.md#vid) · [GEO_R1](../fw/registers.md#geo_r1)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-REF-02.md) → [media · external](PNR-media.md)

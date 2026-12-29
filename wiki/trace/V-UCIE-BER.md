# Measure the raw link error rate

`V-UCIE-BER` · [Guide](../guide.md) · [Design status](../../index.html)

Use the 10⁻¹⁵ limit for the 32 GT/s advanced package. Report bits tested, errors and confidence. Keep negotiated retry active until the next link initialization.

**Review note** · Fault injection exercises recovery. We still need enough measured bits to bound the raw error rate.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-BER)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [IP-UCIE-BER](IP-UCIE-BER.md) → V-UCIE-BER

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [phy](PNR-phy.md)

## 설계 기록 · BER 경계와 재전송 능력

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → [UCIE-BER](IP-UCIE-BER.md) → V-UCIE-BER

**신규 검증 · 차단**

주입 시험이 통과해도 원시 BER의 통계 근거가 필요하다.

## 시험과 합격 기준

재전송 지원·미지원과 오류율 조건을 교차하고 속도 광고를 대조한다. BER 보고에는 비트 수, 오류 수, 신뢰수준과 측정 조건이 필수다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [ucie/999_2](V-ucie-999_2.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)

[상태 해석](../method.md)

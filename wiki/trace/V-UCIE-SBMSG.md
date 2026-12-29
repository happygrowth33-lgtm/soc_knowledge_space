# Reject malformed sideband messages

`V-UCIE-SBMSG` · [Guide](../guide.md) · [Design status](../../index.html)

Vary the opcode, length, destination and payload. Invalid packets must leave control registers and link state unchanged.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBMSG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [IP-UCIE-SBMSG](IP-UCIE-SBMSG.md) → V-UCIE-SBMSG

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_sbreg](PNR-hbf_sbreg.md)

## 설계 기록 · 데이터 유무별 사이드밴드 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → [UCIE-SBMSG](IP-UCIE-SBMSG.md) → V-UCIE-SBMSG

**신규 검증 · 시험 예정**

HBF p.27의 교차 참조와 UCIe 3.0 실제 장 번호를 구분한다.

## 시험과 합격 기준

지원·미지원 opcode, 길이 오류, 중복 응답을 주입하고 손상 패킷이 CSR과 상태를 변경하지 않음을 확인한다.

## 기존 시험을 조사할 출발점

[need/sideband](V-hbf-sideband.md) · [ucie/1004](V-ucie-1004.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg · not_run](PNR-hbf_sbreg.md)

[상태 해석](../method.md)

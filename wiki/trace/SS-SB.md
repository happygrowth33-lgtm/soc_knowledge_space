# Sideband traffic

`SS-SB` · [Guide](../guide.md) · [Design status](../../index.html)

Route requests, track credits and complete transactions in order even after an error.

SoC requirement · [SOC-09](SOC-09.md)

| Requirement | Review |
| --- | --- |
| [Match each sideband reply to its request](IP-UCIE-SBREG.md) | [Test planned](V-UCIE-SBREG.md) |
| [Reject malformed sideband messages](IP-UCIE-SBMSG.md) | [Test planned](V-UCIE-SBMSG.md) |
| [Keep sideband traffic moving](IP-UCIE-SBCREDIT.md) | [Test planned](V-UCIE-SBCREDIT.md) |

## 설계 기록 · 사이드밴드 패킷과 진행 보장

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-SB

레지스터와 메시지의 라우팅, 크레딧, 완료 순서와 오류 복구를 검증한다.

3건 · 시험 예정 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-SBREG](IP-UCIE-SBREG.md) | 사이드밴드 레지스터 요청 | unassessed | [시험 예정](V-UCIE-SBREG.md) | [hbf_sbreg · not_run](PNR-hbf_sbreg.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | 데이터 유무별 사이드밴드 메시지 | unassessed | [시험 예정](V-UCIE-SBMSG.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg · not_run](PNR-hbf_sbreg.md) |
| [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) | 사이드밴드 진행·무결성 | unassessed | [시험 예정](V-UCIE-SBCREDIT.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) |

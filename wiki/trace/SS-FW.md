# NPU firmware

`SS-FW` · [Guide](../guide.md) · [Design status](../../index.html)

Issue each layer on time, log data errors and compare the results of repeated runs.

SoC requirement · [SOC-04](SOC-04.md)

| Requirement | Review |
| --- | --- |
| [Run both models on the same hardware and firmware](IP-npu-R3.md) | [Blocked](V-npu-R3.md) |
| [Avoid idle cycles between expert layers](IP-npu-R14.md) | [Needs evidence](V-npu-R14.md) |
| [Give the control CPU enough time to issue work](IP-npu-R16.md) | [Needs evidence](V-npu-R16.md) |
| [Run flash maintenance in the background](IP-npu-R21.md) | [Needs evidence](V-npu-R21.md) |
| [Keep model outputs on the chip](IP-npu-R22.md) | [Needs evidence](V-npu-R22.md) |
| [Keep attention tiles busy between jobs](IP-npu-R15.md) | [Needs evidence](V-npu-R15.md) |
| [Replay a step after losing a flash page](IP-npu-R19.md) | [Needs evidence](V-npu-R19.md) |
| [Return the same result regardless of timing](IP-npu-R23.md) | [Needs evidence](V-npu-R23.md) |

## 설계 기록 · 실행 제어·펌웨어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-FW

레이어를 기한 안에 발행하고 데이터 오류를 기록한다. 재실행 결과의 일관성을 확인한다.

8건 · blocked 1 · gap 7

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R3](IP-npu-R3.md) | 한 회로와 펌웨어로 여러 모델 실행 | partial | [blocked](V-npu-R3.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R14](IP-npu-R14.md) | 전문가 엔진의 제어 대기 방지 | full | [gap](V-npu-R14.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R16](IP-npu-R16.md) | 제어 CPU의 발행 시간과 점유율 | full | [gap](V-npu-R16.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R21](IP-npu-R21.md) | 백그라운드 플래시 관리 | full | [gap](V-npu-R21.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R22](IP-npu-R22.md) | 호스트 명령 크기와 로짓 보존 | partial | [gap](V-npu-R22.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R15](IP-npu-R15.md) | 어텐션 타일의 제어 대기 방지 | partial | [gap](V-npu-R15.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R19](IP-npu-R19.md) | 플래시 페이지 유실 기록과 스텝 재실행 | partial | [gap](V-npu-R19.md) | [npu_rd_lane · clock tree](PNR-npu_rd_lane.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R23](IP-npu-R23.md) | 쓰기 완료 뒤 읽기와 반복 결정성 | partial | [gap](V-npu-R23.md) | [system · 별도 판정](PNR-system.md) / [software · 별도 판정](PNR-software.md) |

# Memory traffic

`SS-NOC` · [Guide](../guide.md) · [Design status](../../index.html)

Check throughput, tail latency and timing when traffic flows in both directions.

SoC requirement · [SOC-04](SOC-04.md)

| Requirement | Review |
| --- | --- |
| [Move HBM weights around the ring](IP-npu-R2.md) | [Needs evidence](V-npu-R2.md) |
| [Share memory bandwidth across tiles](IP-npu-R9.md) | [Needs evidence](V-npu-R9.md) |
| [Keep the slowest block reads within budget](IP-npu-R10.md) | [Needs evidence](V-npu-R10.md) |
| [Sustain simultaneous HBM reads and writes](IP-npu-R11.md) | [Needs evidence](V-npu-R11.md) |
| [Transfer data both ways between compute dies](IP-npu-R12.md) | [Needs evidence](V-npu-R12.md) |
| [Deliver activations and partial sums on time](IP-npu-R13.md) | [Needs evidence](V-npu-R13.md) |
| [Allow for clock skew between tiles](IP-npu-R17.md) | [Needs evidence](V-npu-R17.md) |
| [Meet the synthesis clock targets](IP-npu-R18.md) | [Needs evidence](V-npu-R18.md) |
| [Stay inside the die area and routing budgets](IP-npu-R20.md) | [Needs evidence](V-npu-R20.md) |

## 설계 기록 · 메모리·인터커넥트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-NOC

동시 접근과 양방향 전송에서 처리량, 꼬리 지연과 타이밍 여유를 확인한다.

9건 · gap 9

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R2](IP-npu-R2.md) | HBM에 둔 가중치 링 | full | [gap](V-npu-R2.md) | [hbm_ctrl_ram · clock tree](PNR-hbm_ctrl_ram.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R9](IP-npu-R9.md) | 메모리 평면의 동시 처리량 | full | [gap](V-npu-R9.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R10](IP-npu-R10.md) | 블록 반환 지연의 99백분위수 | full | [gap](V-npu-R10.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R11](IP-npu-R11.md) | 포트의 읽기·쓰기 동시 처리량 | full | [gap](V-npu-R11.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R12](IP-npu-R12.md) | 다이 간 양방향 브리지 | full | [gap](V-npu-R12.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R13](IP-npu-R13.md) | 두 번째 평면의 활성값과 합계 전송 | full | [gap](V-npu-R13.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R17](IP-npu-R17.md) | 타일 간 클록 위상 여유 | full | [gap](V-npu-R17.md) | [system · 별도 판정](PNR-system.md) |
| [npu/R18](IP-npu-R18.md) | 합성 후 블록·컨트롤러 주파수 | partial | [gap](V-npu-R18.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R20](IP-npu-R20.md) | 다이 면적과 배선 사용률 | partial | [gap](V-npu-R20.md) | [package · 별도 판정](PNR-package.md) |

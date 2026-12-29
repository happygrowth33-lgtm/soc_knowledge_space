# Memory traffic

`SS-NOC` · [Guide](../guide.md) · [Design status](../../index.html)

Check throughput, tail latency and timing when traffic flows in both directions.

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-NOC · [Open this subsystem](../../index.html#arch/SS-NOC)

## Sources and test procedure

[soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) · [soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30)

**Test setup** · Drive 32 tiles, collect latency samples for 4 KiB transfers and repeat under peak ring contention. Keep the traffic mix and observation window in the report.

**Pass criterion** · The 99th percentile stays within 600 cycles for attention and 400 for matrix work without ring traffic. Under peak contention it stays within 1,800 cycles.

**Save for review** · Traffic seed, sample count, latency distribution by workload and tile utilization

Example · [npu/R10](IP-npu-R10.md) → [Needs evidence](V-npu-R10.md) → [system](PNR-system.md) · Separate scope

## Baseline review · 9 requirements

9 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [npu/R2](IP-npu-R2.md) | [soc.md L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L22) | Measure both directions together and verify readback. The controller configuration needs at least 110 GB/s in each direction. | [Needs evidence](V-npu-R2.md) | [hbm_ctrl_ram](PNR-hbm_ctrl_ram.md) · Clock tree<br>[system](PNR-system.md) · Separate scope |
| [npu/R9](IP-npu-R9.md) | [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) | Measure all 32 tiles with and without ring traffic. Check 64 B per cycle and 95% utilization with no ring load. | [Needs evidence](V-npu-R9.md) | [system](PNR-system.md) · Separate scope |
| [npu/R10](IP-npu-R10.md) | [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) | For a 4 KiB return, the 99th percentile may take up to 600 cycles for attention, 400 for matrix work and 1,800 at peak ring contention. | [Needs evidence](V-npu-R10.md) | [system](PNR-system.md) · Separate scope |
| [npu/R11](IP-npu-R11.md) | [soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30) | In one interval, reach 200 GB/s of reads and 60 GB/s of writes through the 30-stage memory model. | [Needs evidence](V-npu-R11.md) | [system](PNR-system.md) · Separate scope |
| [npu/R12](IP-npu-R12.md) | [soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31) | Measure both directions together. Each direction needs 230 GB/s for 256 B words and 180 GB/s for 64 B packets. | [Needs evidence](V-npu-R12.md) | [system](PNR-system.md) · Separate scope |
| [npu/R13](IP-npu-R13.md) | [soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31) | Check one 64 B packet per line per cycle, 128 activations per engine per cycle and 28 GB/s per stack to both dies. | [Needs evidence](V-npu-R13.md) | [system](PNR-system.md) · Separate scope |
| [npu/R17](IP-npu-R17.md) | [soc.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L34) | Transfer data without errors across phase shifts of 1,152 to 1,760 ps. Check that the test can detect a violation outside the range. | [Needs evidence](V-npu-R17.md) | [system](PNR-system.md) · Separate scope |
| [npu/R18](IP-npu-R18.md) | [soc.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L35) | Check each required block at 1.15 GHz or above and the controller at 500 MHz or above under typical pre-route conditions. | [Needs evidence](V-npu-R18.md) | [attn_tile](PNR-attn_tile.md) · Wires drawn<br>[system](PNR-system.md) · Separate scope |
| [npu/R20](IP-npu-R20.md) | [soc.md L37](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L37) | On each 33 × 26 mm die, allow up to 60 mm² for added cells and RAM. Check each route against the 60% track-use limit. | [Needs evidence](V-npu-R20.md) | [package](PNR-package.md) · Separate scope |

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

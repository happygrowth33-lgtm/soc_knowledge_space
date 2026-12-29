# Architecture requirements

[LLM wiki](LLM.md) · [Latest retests](retests.md) · [Dashboard](../index.html#arch/ARD-01) · [End-to-end trace CSV](architecture.csv) · [Original Korean overview](ARD-ko.md)

The design pairs two compute dies with four HBF stacks and eight HBM4 stacks. The NPU reads expert weights from flash and uses HBM for active data. The architecture review asks whether this path stays fast, correct and recoverable under load.

## How to read the review

ARD-01 through ARD-06 organize the 200 baseline requirements. ARD-07 through ARD-10 cover 62 proposed NAND and UCIe requirements. The ten architecture goals and the integration tests below are project decisions. Only the individual verification records carry test outcomes.

Start with a system question. Each goal links to the original sources, its SoC allocation and every subsystem. A subsystem page shows its test procedure, evidence to collect, every IP pass criterion and all physical targets.

The PDF page numbers count from the first page. UCIe links lead to the publisher’s access page. Use the section number and PDF page in the cited edition. Design file links use the pinned project revision. NPU budgets come from the project design. Supplier announcements identify candidates and cannot establish device timing limits.

## Architecture and current review

| Goal | Design question | SoC | IP count | Review status |
| --- | --- | --- | --- | --- |
| [ARD-01](trace/ARD-01.md) | Can one HBF stack feed the host at speed grade 3? | [SOC-01](trace/SOC-01.md) | 16 | 3 passed · 11 need evidence · 1 blocked · 1 deferred |
| [ARD-02](trace/ARD-02.md) | Can an independent host exchange HBF traffic without losing a request? | [SOC-02](trace/SOC-02.md) | 20 | 8 passed · 9 need evidence · 2 blocked · 1 deferred |
| [ARD-03](trace/ARD-03.md) | Can the host trust a page after a retry, remap or restart? | [SOC-03](trace/SOC-03.md) | 55 | 27 passed · 26 need evidence · 2 blocked · 0 deferred |
| [ARD-04](trace/ARD-04.md) | Can one NPU configuration run both target models correctly and on time? | [SOC-04](trace/SOC-04.md) | 23 | 0 passed · 21 need evidence · 1 blocked · 0 deferred · 1 model only |
| [ARD-05](trace/ARD-05.md) | Can the assembled stack detect, repair and isolate damaged connections? | [SOC-05](trace/SOC-05.md) | 36 | 3 passed · 32 need evidence · 0 blocked · 1 deferred |
| [ARD-06](trace/ARD-06.md) | Can firmware start, monitor and recover a partially failed device? | [SOC-06](trace/SOC-06.md) | 50 | 8 passed · 36 need evidence · 2 blocked · 4 deferred |
| [ARD-07](trace/ARD-07.md) | Which NAND devices can we configure without guessing their capabilities? | [SOC-07](trace/SOC-07.md) | 9 | 5 planned · 3 blocked · 1 conditional |
| [ARD-08](trace/ARD-08.md) | How much bandwidth can the NAND sustain after heat, retries and wear? | [SOC-08](trace/SOC-08.md) | 12 | 7 planned · 4 blocked · 1 conditional |
| [ARD-09](trace/ARD-09.md) | Does the UCIe data path preserve every accepted transaction? | [SOC-09](trace/SOC-09.md) | 22 | 14 planned · 5 blocked · 3 conditional |
| [ARD-10](trace/ARD-10.md) | Will the packaged UCIe link train, recover and interoperate in the field? | [SOC-10](trace/SOC-10.md) | 19 | 7 planned · 8 blocked · 4 conditional |

## Walk through one example

[HBF Table 4 on page 16](../raw/hbf.pdf#page=16) lists a maximum of 3.072 TB/s for speed grade 3. The project tests that target across all 16 channels in one measurement window. [ARD-01](trace/ARD-01.md) → [SOC-01](trace/SOC-01.md) → [SS-IO](trace/SS-IO.md) → [IP-hbf-rate](trace/IP-hbf-rate.md) → [V-hbf-rate](trace/V-hbf-rate.md) → [PNR-hbf_base_die_ch](trace/PNR-hbf_base_die_ch.md).

The adapter has a raw-rate test. Simultaneous useful payload still needs evidence. The base die channel reached clock tree construction in a historical ASAP7 run. The thermal performance of the assembled stack has its own review in [ARD-08](trace/ARD-08.md).

## All 34 subsystems

The final column refers to the example IP only. Open the subsystem to see every requirement.

| Goal | Subsystem | Example requirement | Example status |
| --- | --- | --- | --- |
| [ARD-01](trace/ARD-01.md) | [SS-IO · Channel bandwidth](trace/SS-IO.md) | [need/rate](trace/IP-hbf-rate.md) | [gap](trace/V-hbf-rate.md) |
| [ARD-01](trace/ARD-01.md) | [SS-READ · Host reads](trace/SS-READ.md) | [need/read_sizes](trace/IP-hbf-read_sizes.md) | [pass](trace/V-hbf-read_sizes.md) |
| [ARD-01](trace/ARD-01.md) | [SS-WRITE · Host writes](trace/SS-WRITE.md) | [need/write_sizes](trace/IP-hbf-write_sizes.md) | [gap](trace/V-hbf-write_sizes.md) |
| [ARD-02](trace/ARD-02.md) | [SS-ADAPTER · UCIe adapter and PHY](trace/SS-ADAPTER.md) | [ucie/1064](trace/IP-ucie-1064.md) | [blocked](trace/V-ucie-1064.md) |
| [ARD-02](trace/ARD-02.md) | [SS-AOU · AXI over UCIe](trace/SS-AOU.md) | [ucie/3366.1](trace/IP-ucie-3366.1.md) | [gap](trace/V-ucie-3366.1.md) |
| [ARD-03](trace/ARD-03.md) | [SS-CMD · NAND scheduling](trace/SS-CMD.md) | [nand/N05](trace/IP-nand-N05.md) | [pass](trace/V-nand-N05.md) |
| [ARD-03](trace/ARD-03.md) | [SS-BOOT · Boot and recovery](trace/SS-BOOT.md) | [nand/N12](trace/IP-nand-N12.md) | [pass](trace/V-nand-N12.md) |
| [ARD-03](trace/ARD-03.md) | [SS-MEDIA · NAND device model](trace/SS-MEDIA.md) | [nand/N19](trace/IP-nand-N19.md) | [gap](trace/V-nand-N19.md) |
| [ARD-03](trace/ARD-03.md) | [SS-ECC · Error correction and retry](trace/SS-ECC.md) | [nand/N30](trace/IP-nand-N30.md) | [blocked](trace/V-nand-N30.md) |
| [ARD-03](trace/ARD-03.md) | [SS-FTL · Block management](trace/SS-FTL.md) | [nand/N39](trace/IP-nand-N39.md) | [pass](trace/V-nand-N39.md) |
| [ARD-04](trace/ARD-04.md) | [SS-EXEC · Expert and attention engines](trace/SS-EXEC.md) | [npu/R1](trace/IP-npu-R1.md) | [gap](trace/V-npu-R1.md) |
| [ARD-04](trace/ARD-04.md) | [SS-NOC · Memory traffic](trace/SS-NOC.md) | [npu/R10](trace/IP-npu-R10.md) | [gap](trace/V-npu-R10.md) |
| [ARD-04](trace/ARD-04.md) | [SS-FW · NPU firmware](trace/SS-FW.md) | [npu/R16](trace/IP-npu-R16.md) | [gap](trace/V-npu-R16.md) |
| [ARD-05](trace/ARD-05.md) | [SS-TSV · Vertical connections](trace/SS-TSV.md) | [tsv/T04](trace/IP-tsv-T04.md) | [gap](trace/V-tsv-T04.md) |
| [ARD-05](trace/ARD-05.md) | [SS-REPAIR · Lane repair](trace/SS-REPAIR.md) | [tsv/T11](trace/IP-tsv-T11.md) | [gap](trace/V-tsv-T11.md) |
| [ARD-05](trace/ARD-05.md) | [SS-PKG · Die and package](trace/SS-PKG.md) | [tsv/T23](trace/IP-tsv-T23.md) | [gap](trace/V-tsv-T23.md) |
| [ARD-06](trace/ARD-06.md) | [SS-MGMT · Device management](trace/SS-MGMT.md) | [need/mmio](trace/IP-hbf-mmio.md) | [pass](trace/V-hbf-mmio.md) |
| [ARD-06](trace/ARD-06.md) | [SS-POWER · Power and reset](trace/SS-POWER.md) | [need/power_up](trace/IP-hbf-power_up.md) | [blocked](trace/V-hbf-power_up.md) |
| [ARD-06](trace/ARD-06.md) | [SS-THERM · Thermal control](trace/SS-THERM.md) | [need/heat](trace/IP-hbf-heat.md) | [gap](trace/V-hbf-heat.md) |
| [ARD-06](trace/ARD-06.md) | [SS-TEST · Test and access control](trace/SS-TEST.md) | [sys/S15](trace/IP-sys-S15.md) | [gap](trace/V-sys-S15.md) |
| [ARD-06](trace/ARD-06.md) | [SS-QUAL · Product qualification](trace/SS-QUAL.md) | [sys/S34](trace/IP-sys-S34.md) | [gap](trace/V-sys-S34.md) |
| [ARD-07](trace/ARD-07.md) | [SS-PROFILE · NAND selection](trace/SS-PROFILE.md) | [NAND-REF-01](trace/IP-NAND-REF-01.md) | [planned](trace/V-NAND-REF-01.md) |
| [ARD-07](trace/ARD-07.md) | [SS-ONFI · ONFI discovery](trace/SS-ONFI.md) | [NAND-ONFI-01](trace/IP-NAND-ONFI-01.md) | [planned](trace/V-NAND-ONFI-01.md) |
| [ARD-08](trace/ARD-08.md) | [SS-SUPPLY · NAND bandwidth](trace/SS-SUPPLY.md) | [NAND-BW-01](trace/IP-NAND-BW-01.md) | [planned](trace/V-NAND-BW-01.md) |
| [ARD-08](trace/ARD-08.md) | [SS-MARGIN · Read recovery](trace/SS-MARGIN.md) | [NAND-ECC-03](trace/IP-NAND-ECC-03.md) | [blocked](trace/V-NAND-ECC-03.md) |
| [ARD-08](trace/ARD-08.md) | [SS-LIFE · Device lifetime](trace/SS-LIFE.md) | [NAND-LIFE-03](trace/IP-NAND-LIFE-03.md) | [blocked](trace/V-NAND-LIFE-03.md) |
| [ARD-09](trace/ARD-09.md) | [SS-STREAM · AXI streaming](trace/SS-STREAM.md) | [UCIE-AOU](trace/IP-UCIE-AOU.md) | [blocked](trace/V-UCIE-AOU.md) |
| [ARD-09](trace/ARD-09.md) | [SS-REPLAY · Link retries](trace/SS-REPLAY.md) | [UCIE-CRC](trace/IP-UCIE-CRC.md) | [planned](trace/V-UCIE-CRC.md) |
| [ARD-09](trace/ARD-09.md) | [SS-IFACE · FDI and RDI](trace/SS-IFACE.md) | [UCIE-STALL](trace/IP-UCIE-STALL.md) | [planned](trace/V-UCIE-STALL.md) |
| [ARD-09](trace/ARD-09.md) | [SS-SB · Sideband traffic](trace/SS-SB.md) | [UCIE-SBREG](trace/IP-UCIE-SBREG.md) | [planned](trace/V-UCIE-SBREG.md) |
| [ARD-10](trace/ARD-10.md) | [SS-TRAIN · Link training](trace/SS-TRAIN.md) | [UCIE-TRAIN](trace/IP-UCIE-TRAIN.md) | [planned](trace/V-UCIE-TRAIN.md) |
| [ARD-10](trace/ARD-10.md) | [SS-SI · Signal integrity](trace/SS-SI.md) | [UCIE-BER](trace/IP-UCIE-BER.md) | [blocked](trace/V-UCIE-BER.md) |
| [ARD-10](trace/ARD-10.md) | [SS-LINKFW · Link management](trace/SS-LINKFW.md) | [UCIE-LOG](trace/IP-UCIE-LOG.md) | [planned](trace/V-UCIE-LOG.md) |
| [ARD-10](trace/ARD-10.md) | [SS-COMPLY · Compliance testing](trace/SS-COMPLY.md) | [UCIE-GOLD](trace/IP-UCIE-GOLD.md) | [blocked](trace/V-UCIE-GOLD.md) |

## Which physical results need another review?

These blocks have recorded ASAP7 results. Check the changes below before relying on the old timing or routing numbers. Each goal lists all its physical targets, including work outside the block flow.

| Block | Recorded stage | What changed or needs checking |
| --- | --- | --- |
| [hbf_base_die_ch](trace/PNR-hbf_base_die_ch.md) | Clock tree | Repeat the integration test after changes to the read and write paths. |
| [hbf_dat](trace/PNR-hbf_dat.md) | Clock tree | The write plane now handles ownership and preemption differently. |
| [hbf_rd_core](trace/PNR-hbf_rd_core.md) | Clock tree | Check timing again for the read directory. |
| [hbf_rd_dir](trace/PNR-hbf_rd_dir.md) | Block accepted | The read plane now handles retries and read ownership differently. |
| [hbf_wr_ctl](trace/PNR-hbf_wr_ctl.md) | Block accepted | Check the write directory connections and timing. |
| [hbf_wr_dir](trace/PNR-hbf_wr_dir.md) | Block accepted | The signal that confirms a mapping update has changed. |
| [ucie_adapter_wrap](trace/PNR-ucie_adapter_wrap.md) | Clock tree | Repeat synthesis and routing after changes to the header and CRC input order. |

## Reproduce a result

```sh
python3 tools/context.py ARD-01 --full
python3 tools/context.py SS-ECC
python3 tools/status.py trace nand/N30
```

[Source documents](../raw/README.md) · [HBF evidence](HBF.md) · [Register guide](guide.md) · [Review method in Korean](method.md)

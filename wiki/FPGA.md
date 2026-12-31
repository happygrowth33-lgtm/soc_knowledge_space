# FPGA verification by requirement

[FPGA dashboard](../index.html#fpga/need/retry) · [SDD tracker](../sdd.html#need/retry) · [Database](../db/README.md)

Of 262 requirements, 4 have evidence from the latest physical test and 8 more have evidence only from earlier tests. The other 250 have no recorded board test.

A **scenario** checks one defined behavior on a physical KV260. A **component** check covers part of a wider protocol or data path. Each row records the remaining acceptance conditions. Timing closure in Vivado alone gives no board credit.

## Implementation and board runs

| Probe | Implementation | MHz | Setup / hold (ns) | Physical log | Bitstream SHA-256 prefix |
| --- | --- | --- | --- | --- | --- |
| [K26-SLICE0](../runs/2026-12-31-slice0/README.md) | [Eight-entry snapshots with direct plane status](../runs/2026-12-31-slice0/fpga/timing.rpt) | 100 | +2.775 / +0.016 | [KV260 pass](../runs/2026-12-31-slice0/fpga/board.log) | `396b42947b43` |
| [K26-SLICEQ](../runs/2026-12-31-sliceq/README.md) | [Eight-entry snapshots with queued plane status](../runs/2026-12-31-sliceq/fpga/timing.rpt) | 100 | +2.988 / +0.016 | [KV260 pass](../runs/2026-12-31-sliceq/fpga/board.log) | `df6e0b1598d4` |
| [K26-PICK0](../runs/2026-12-31-pick0/README.md) | [One-hot arbitration with direct plane status](../runs/2026-12-31-pick0/fpga/timing.rpt) | 100 | +2.049 / +0.024 | [KV260 pass](../runs/2026-12-31-pick0/fpga/board.log) | `99cf703953c2` |
| [K26-CAPQ](../runs/2026-12-31-capq/README.md) | [Captured grant payloads with queued plane status](../runs/2026-12-31-capq/fpga/timing.rpt) | 100 | +3.211 / +0.019 | [KV260 pass](../runs/2026-12-31-capq/fpga/board.log) | `c5fc2cb936b9` |
| [K26-EVTBND](../runs/2026-12-31-evtbnd/README.md) | [RX sequence window · 50 MHz](../runs/2026-12-31-evtbnd/fpga/timing.rpt) | 50 | +14.276 / +0.013 | [KV260 pass](../runs/2026-12-31-evtbnd/fpga/board.log) | `8aa7c86666fb` |
| [K26-TAGQ](../runs/2026-12-31-tagq/README.md) | [Queued directory · FIFO plane tags](../runs/2026-12-31-tagq/fpga/timing.rpt) | 100 | +3.383 / +0.016 | [KV260 pass](../runs/2026-12-31-tagq/fpga/board.log) | `415055e805c8` |
| [K26-DUOQ](../runs/2026-12-31-duoq/README.md) | [Queued directory · transfer selects](../runs/2026-12-31-duoq/fpga/timing.rpt) | 100 | +2.945 / +0.016 | [KV260 pass](../runs/2026-12-31-duoq/fpga/board.log) | `3bd25762dc0a` |
| [K26-TILEQ](../runs/2026-12-31-tileq/README.md) | [Grouped directory mux · queued](../runs/2026-12-31-tileq/fpga/timing.rpt) | 100 | +4.114 / +0.015 | [KV260 pass](../runs/2026-12-31-tileq/fpga/board.log) | `9f892d7cd850` |
| [K26-TILE](../runs/2026-12-31-tile/README.md) | [Grouped directory mux · unqueued](../runs/2026-12-31-tile/fpga/timing.rpt) | 100 | +3.750 / +0.024 | [KV260 pass](../runs/2026-12-31-tile/fpga/board.log) | `292592c9b157` |
| [K26-DIRECT](../runs/2026-12-31-direct/README.md) | [Direct grants on the 32-plane directory](../runs/2026-12-31-direct/fpga/timing.rpt) | 100 | +3.548 / +0.019 | [KV260 pass](../runs/2026-12-31-direct/fpga/board.log) | `3a024bcd8519` |
| [K26-RESET](../runs/2026-12-31-reset/README.md) | [Reset candidate on the 32-plane directory](../runs/2026-12-31-reset/fpga/timing.rpt) | 100 | +3.658 / +0.011 | [KV260 pass](../runs/2026-12-31-reset/fpga/board.log) | `33ea2527a20b` |
| [K26-STRESS](../runs/2026-12-30-cloud/README.md) | [Cancellation and retry](../runs/2026-12-30-cloud/fpga/timing.rpt) | 100 | +3.756 / +0.020 | [KV260 pass](../runs/2026-12-30-cloud/fpga/board.log) | `cc9c67fd8f31` |
| [K26-GRANT](../runs/2026-12-30-directory/README.md) | [Directory grant and queue](../runs/2026-12-30-directory/fpga/timing.rpt) | 100 | +4.100 / +0.021 | [KV260 pass](../runs/2026-12-30-directory/fpga/board.log) | `58eb24031329` |
| [K26-RETRY](../runs/2026-12-29-retry/README.md) | [Retry state and Format 6](../runs/2026-12-29-retry/fpga/timing.rpt) | 100 | +5.469 / +0.020 | [KV260 pass](../runs/2026-12-29-retry/fpga/board.log) | `ad5c3e47b15f` |

## K26-SLICE0 · Eight-entry snapshots with direct plane status

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-SLICEQ · Eight-entry snapshots with queued plane status

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-PICK0 · One-hot arbitration with direct plane status

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-CAPQ · Captured grant payloads with queued plane status

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-EVTBND · RX sequence window · 50 MHz

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [ucie/1014](trace/V-ucie-1014.md) | Scenario | The hardware compared 2,075 RX outputs on every cycle of eight 64-cycle reference sequences. | Inject each individual payload and header bit and check the standard CRC independently. |
| [UCIE-CANCEL](trace/V-UCIE-CANCEL.md) | Component | All 145 cancel assertions matched the reference at the RX boundary. | Confirm cancelled data never reaches AXI or application state. |
| [UCIE-CRC](trace/V-UCIE-CRC.md) | Component | RX replay matched 64 CRC or framing events across 512 cycles. | Check the independent padding oracle and each CRC bit. |
| [UCIE-HDR](trace/V-UCIE-HDR.md) | Component | The receiver matched the reference on 45 ACK-valid cycles, including the response number and kind. | Cover reserved encodings, PID fields and exhaustive header mutations. |
| [ucie/999_2](trace/V-ucie-999_2.md) | Component | The event-window RTL reported 21 sequence errors and 156 accepted payloads. All eight deliberate comparison errors were detected. | Prove ordering across repeated losses and ACK drops with a sender and a complete link. |

## K26-TAGQ · Queued directory · FIFO plane tags

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-DUOQ · Queued directory · transfer selects

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-TILEQ · Grouped directory mux · queued

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-TILE · Grouped directory mux · unqueued

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-DIRECT · Direct grants on the 32-plane directory

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-RESET · Reset candidate on the 32-plane directory

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-STRESS · Cancellation and retry

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [nand/N29](trace/V-nand-N29.md) | Scenario | For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. | Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. | The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. | Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. | This is the directory status. Check all final host response codes and data in the channel. |

## K26-GRANT · Directory grant and queue

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | Exercised 32 independent planes, queue drain and bypass for 64 seeds. | Test physical NAND units and bus ownership under a controlled long stall. |
| [nand/N29](trace/V-nand-N29.md) | Component | Checked the requested read level on 64 buffers under stalls. | This probe did not inject a bad fill or exhaust the retry limit. |
| [need/retry](trace/V-hbf-retry.md) | Component | Checked stage propagation during 4,096 transfers. | Exercise retry decisions and physical voltage selection. |

## K26-RETRY · Retry state and Format 6

| Requirement | Scope | Passed on KV260 | Still unverified on this probe |
| --- | --- | --- | --- |
| [NAND-ECC-03](trace/V-NAND-ECC-03.md) | Scenario | Exercised four page invalidation cases during host retry. | Page generation, data comparison, eviction and reset remain open on hardware. |
| [nand/N29](trace/V-nand-N29.md) | Scenario | 16 synthetic plane outcomes and four host invalidations. | Verify the returned payload and terminal status at the host interface. |
| [nand/N30](trace/V-nand-N30.md) | Scenario | Checked the host retry state after four invalidations covering the same page, a neighbour, the same block and a different block. | The replacement payload was checked over 64 beats in simulation. Exercise a real move and compare the payload on hardware. |
| [need/retry](trace/V-hbf-retry.md) | Scenario | Checked retry decisions in 16 controlled plane outcomes, including writer contention. | Measure voltage changes on a flash device and check returned bytes. |
| [UCIE-CRC](trace/V-UCIE-CRC.md) | Component | Exercised the CRC function on 1,008 basis vectors plus all-zero and ramp patterns. | Validate both receiver halves and reject faulty traffic against an independent implementation. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | Checked the plane's decision for 16 modeled outcomes. | Check host-visible status encoding, payload and error routing. |
| [need/ucie](trace/V-hbf-ucie.md) | Component | Exercised the Format 6 header builder and CRC function in isolation. | Exercise negotiation, flow control, traffic recovery and a real peer. |
| [ucie/1014](trace/V-ucie-1014.md) | Component | Checked 765 header combinations and a 126-byte CRC input with 1,008 basis vectors, zeros and a ramp. | Test both flit halves, injected errors, receiver rejection and retry. |

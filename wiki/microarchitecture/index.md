# Micro Architecture Planning

[LLM wiki](../LLM.md) · [Dashboard](../../index.html#ma/) · [Allocation trace](trace.csv) · [Authoring guide](../../planning/README.md)

Each plan has its own ID and revision. The same IP can contribute to several plans. Proposals remain outside the reviewed design. All plans await design review.

| Plan | Interface | State | IP requirements |
|---|---|---|---|
| [MA-ACCESS · Access interlocks](MA-ACCESS.md) | Debug lock | draft | 4 |
| [MA-ADMIN · Management register file](MA-ADMIN.md) | CSR, sideband and always-on domain | draft | 6 |
| [MA-AREA · Floorplan envelopes](MA-AREA.md) | Base die, compute dies and bumps | draft | 2 |
| [MA-ATTN · Attention tile and KV buffering](MA-ATTN.md) | KV buffer and attention datapath | draft | 1 |
| [MA-BIST · Self-test sequencer](MA-BIST.md) | Admin command and test range | draft | 6 |
| [MA-BLOCK · Bad-block retirement](MA-BLOCK.md) | Block table and spare allocator | draft | 5 |
| [MA-BOND · Stack connectivity](MA-BOND.md) | Bond map, keepouts and supply grid | draft | 7 |
| [MA-BRIDGE · Compute die bridge](MA-BRIDGE.md) | Remote activation and reduction ports | draft | 3 |
| [MA-CHANNEL · Channel partitioning](MA-CHANNEL.md) | HBF stack ingress | draft | 6 |
| [MA-CLK · Reference and identity capture](MA-CLK.md) | Clock tree and always-on straps | draft | 3 |
| [MA-COHERENCE · Read-after-write ordering](MA-COHERENCE.md) | HBF route and memory mesh | draft | 3 |
| [MA-COMMAND · NAND command arbiter](MA-COMMAND.md) | Boot and normal command ports | draft | 11 |
| [MA-CONFIG · Job table dispatch](MA-CONFIG.md) | Firmware compiler and controller | draft | 3 |
| [MA-CORE · NAND geometry adapter](MA-CORE.md) | Core pins and address decoder | draft | 4 |
| [MA-DMA · Channel DMA recovery](MA-DMA.md) | HBM, channel DMA and HBF | draft | 1 |
| [MA-ER-AUTO · Automatic erase scheduling](MA-ER-AUTO.md) | Program scheduler and block metadata | draft | 6 |
| [MA-ER-SEC · Management erase sequencer](MA-ER-SEC.md) | Admin range command | draft | 2 |
| [MA-EXPERT · Expert compute tile](MA-EXPERT.md) | Job record, activation and weight buffers | draft | 2 |
| [MA-FAULT · Package fault containment](MA-FAULT.md) | Channel status, step control and firmware | draft | 6 |
| [MA-HOST · Host work and maintenance](MA-HOST.md) | Mailbox, channel DMA and model buffers | draft | 3 |
| [MA-ID · Transaction identity](MA-ID.md) | Group reads and control replies | draft | 4 |
| [MA-ISSUE · Tile issue schedule](MA-ISSUE.md) | RISC-V control and job records | draft | 4 |
| [MA-LINK-DATA · UCIe flit data path](MA-LINK-DATA.md) | AXI ports and streaming adapter | draft | 7 |
| [MA-LINK-STATE · UCIe link control](MA-LINK-STATE.md) | Adapter LSM and physical partner | draft | 9 |
| [MA-LOG · Channel event capture](MA-LOG.md) | Health counters, logs and IRQ | draft | 4 |
| [MA-MEDIA · Media reliability envelope](MA-MEDIA.md) | Array characterization and ECC | draft | 7 |
| [MA-MEM · Memory mesh arbitration](MA-MEM.md) | Tile requests, ring and HBM ports | draft | 5 |
| [MA-MODEL-PERF · Whole-step performance model](MA-MODEL-PERF.md) | Model schedule and resource timings | draft | 1 |
| [MA-PROFILE · HBF streaming profile](MA-PROFILE.md) | Partner advertisement and protocol selection | draft | 6 |
| [MA-PROPOSED-COMPLY · Link compliance plan](MA-PROPOSED-COMPLY.md) | Independent partner and package fixture | proposed | 3 |
| [MA-PROPOSED-IFACE · UCIe boundary handshakes](MA-PROPOSED-IFACE.md) | FDI and RDI | proposed | 4 |
| [MA-PROPOSED-LIFE · NAND service life policy](MA-PROPOSED-LIFE.md) | Refresh schedule and health telemetry | proposed | 4 |
| [MA-PROPOSED-LINKFW · Link discovery and management](MA-PROPOSED-LINKFW.md) | Management registers and firmware | proposed | 6 |
| [MA-PROPOSED-MARGIN · NAND correction margin](MA-PROPOSED-MARGIN.md) | Page layout and correction engine | proposed | 4 |
| [MA-PROPOSED-ONFI · NAND device bring-up](MA-PROPOSED-ONFI.md) | Parameter page and ready pin | proposed | 4 |
| [MA-PROPOSED-PROFILE · Candidate NAND devices](MA-PROPOSED-PROFILE.md) | Device characterization and array model | proposed | 5 |
| [MA-PROPOSED-REPLAY · Flit replay design review](MA-PROPOSED-REPLAY.md) | Retry window and sequence state | proposed | 8 |
| [MA-PROPOSED-SB · Sideband transaction control](MA-PROPOSED-SB.md) | Sideband parser and credit return | proposed | 3 |
| [MA-PROPOSED-SI · Physical lane margins](MA-PROPOSED-SI.md) | x64 bumps, receiver and sideband | proposed | 5 |
| [MA-PROPOSED-STREAM · HBF stream startup](MA-PROPOSED-STREAM.md) | Streaming Format 6 and AXI mapping | proposed | 7 |
| [MA-PROPOSED-SUPPLY · Array throughput sizing](MA-PROPOSED-SUPPLY.md) | Independent planes and channel scheduler | proposed | 4 |
| [MA-PROPOSED-TRAIN · Lane training and repair](MA-PROPOSED-TRAIN.md) | Sideband, lane map and calibrator | proposed | 5 |
| [MA-QUAL · Production qualification](MA-QUAL.md) | Package fixtures and test records | draft | 8 |
| [MA-RAILS · Power sequencing](MA-RAILS.md) | Supply monitors and reset release | draft | 6 |
| [MA-READ-AXI · AXI read ingress](MA-READ-AXI.md) | Read address and return channels | draft | 5 |
| [MA-READ-ECC · Tagged ECC pipeline](MA-READ-ECC.md) | Read plane, BCH decoder and R channel | draft | 5 |
| [MA-READ-RETRY · Read retry and remap](MA-READ-RETRY.md) | Read plane and block lookup | draft | 4 |
| [MA-READ-SENSE · Sense and transfer overlap](MA-READ-SENSE.md) | NAND latches and read scheduler | draft | 4 |
| [MA-STA · Clock and reset crossings](MA-STA.md) | Clock constraints and synchronizers | draft | 4 |
| [MA-START · Boot and reset sequencing](MA-START.md) | Channel initialization and NAND boot | draft | 7 |
| [MA-TABLE · Persistent boot map](MA-TABLE.md) | Boot reader, metadata writer and map RAM | draft | 11 |
| [MA-TEST · Test port selection](MA-TEST.md) | IEEE 1500 and direct access | draft | 3 |
| [MA-THERM · Thermal rate control](MA-THERM.md) | Temperature monitor and channel credits | draft | 8 |
| [MA-TRIP · Emergency power shutdown](MA-TRIP.md) | Sensor watchdog and power supervisor | draft | 3 |
| [MA-TSV-ADMIN · Repair command sequencer](MA-TSV-ADMIN.md) | Repair capability and result registers | draft | 5 |
| [MA-TSV-DATA · Vertical data path](MA-TSV-DATA.md) | Base die and core die pins | draft | 4 |
| [MA-TSV-DIAG · Vertical wire diagnostics](MA-TSV-DIAG.md) | BIST patterns and die loopback | draft | 8 |
| [MA-TSV-REPAIR · Vertical spare selection](MA-TSV-REPAIR.md) | Spare muxes and persistent repair map | draft | 10 |
| [MA-UPDATE · Firmware and data protection](MA-UPDATE.md) | Image staging and storage policy | draft | 5 |
| [MA-VECTOR · Vector score and block selection](MA-VECTOR.md) | Score lanes and top-k selector | draft | 1 |
| [MA-WEAR · Wear and refresh policy](MA-WEAR.md) | Read counters, erase counts and zone map | draft | 9 |
| [MA-WEIGHT · Expert weight delivery](MA-WEIGHT.md) | HBM ring and expert adapter | draft | 3 |
| [MA-WR-COLLECT · Write fragment collection](MA-WR-COLLECT.md) | Write ingress and pending-page directory | draft | 4 |
| [MA-WR-PROG · Page program ordering](MA-WR-PROG.md) | Write plane and NAND interface | draft | 7 |
| [MA-WR-RESP · Write completion and recovery](MA-WR-RESP.md) | Program status, replacement and AXI response | draft | 5 |

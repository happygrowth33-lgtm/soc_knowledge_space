#!/usr/bin/env python3
"""Verify generated offsets with the RV32 ABI and the design's box.h."""
import json
import subprocess
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
fw = json.loads((root / "data/fw.json").read_text())
design = Path(sys.argv[1]).resolve()
checks = ['#include "box.h"', '#include "hbf_regs.h"']
for name, layout in fw["structs"].items():
    checks.append(f'_Static_assert(sizeof({name}) == {layout["size"]}, "{name}");')
    for field in layout["members"]:
        key = field["name"]
        checks.append(f'_Static_assert(__builtin_offsetof({name},{key}) == {field["offset"]}, "{key}");')
        size = field["count"] * field["stride"]
        checks.append(f'_Static_assert(sizeof((({name}*)0)->{key}) == {size}, "{key}");')
for name, value in fw["enums"].items():
    checks.append(f'_Static_assert({name} == {value}, "{name}");')
for item in fw["fixed"]:
    if item["name"].startswith("DMA_"):
        checks.append(f'_Static_assert(BUS + {item["name"]} == {item["address"]}u, "{item["name"]}");')
checks.extend(['_Static_assert(HBF_RDCFG_MAX_LVL_MASK == 0x70u, "level");',
               '_Static_assert(HBF_RDCFG_RETRY_HOST_WORD_OFFSET == 0x330u, "retry");',
               '_Static_assert(HBF_ISTAT_CAUSE_MASK == 0x7fffu, "interrupt");'])
subprocess.run(["clang", "-target", "riscv32-unknown-elf", "-ffreestanding", "-std=gnu11",
                "-Werror", "-fsyntax-only", "-x", "c", "-I", design / "sw/ctl", "-I", root / "include", "-"],
               input="\n".join(checks) + "\n", text=True, check=True)
print(f"RV32 ABI: {len(checks) - 2} compile-time checks passed")

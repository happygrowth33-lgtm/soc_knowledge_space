#!/usr/bin/env python3
"""Extract the pinned CSR table, HAL addresses and mailbox ABI without executing design code."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REV = json.loads((ROOT / "data/design.json").read_text())["review"]


def extract(repo, spec):
    def source(f):
        return subprocess.check_output(["git", "-C", repo, "show", f"{REV}:{f}"]).decode()

    if hashlib.sha256(spec.read_bytes()).hexdigest() != "dede9520918971e059b682ed132ca1717cf247aa350c580b35891b66edc79a04":
        raise ValueError("HBF text pagination differs from the pinned extract")
    page, lineno = {}, 1
    for i, line in enumerate(spec.read_text().split("\n"), 1):
        lineno += line.count("\f")
        page[i] = lineno
    csr = ast.parse(source("rtl/hbf/gen_csr.py"))
    table = next(n.value for n in csr.body if isinstance(n, ast.Assign) and n.targets[0].id == "REGS")
    regs = []
    for expr in table.elts:
        addr, size, name, line, fields = ast.literal_eval(expr)
        record = dict(offset=addr, size=size, name=name, line=expr.lineno, spec_line=line,
                      page=page.get(line), fields=[])
        for f, fld in zip(fields, expr.elts[4].elts, strict=True):
            hi, lo, field, access, rst, ln, meaning = f
            record["fields"].append(dict(name=field, high=hi, low=lo, access=access, reset=rst,
                                         line=fld.lineno, spec_line=ln, page=page.get(ln), meaning=meaning))
        regs.append(record)

    box = source("sw/ctl/box.h")
    memory = source("sw/ctl/ctl.ld")
    base = int(re.search(r"box = (0x[0-9A-Fa-f]+)", memory)[1], 0)
    structs = {}
    for body, name in re.findall(r"typedef struct \{([^}]*?)\}\s+(\w+);", re.sub(r"//.*", "", box)):
        size, members = 0, []
        for row in body.strip().rstrip(";").split(";"):
            t, names = row.split(None, 1)
            unit = 4 if t == "u32" else structs[t]["size"]
            for item in names.split(","):
                ident, n = re.fullmatch(r"(\w+)(?:\[(\d+)])?", item.strip()).groups()
                count = int(n or 1)
                members.append(dict(name=ident, offset=size, count=count, stride=unit, type=t))
                size += count * unit
        structs[name] = dict(size=size, members=members)
    enums = {}
    for items in re.findall(r"enum \{([^}]+)\}", box):
        for i, item in enumerate(items.split(",")):
            symbol = item.strip()
            if not re.fullmatch(r"\w+", symbol):
                raise ValueError(symbol)
            enums[symbol] = i
    hal = source("sw/ctl/hal.h")
    bases, fixed = {}, []
    for i, line in enumerate(hal.splitlines(), 1):
        m = re.match(r"#define (ROM_BASE|TIMER|SYS|UART|RAM_BASE|PKT|COUNTERS|BUS|WINDOW) (0x\w+)u", line)
        if m:
            bases[m[1]] = int(m[2], 0)
        m = re.match(r"#define (\w+) R32\((\w+)(?: \+ (0x\w+))?\)", line)
        if m:
            fixed.append(dict(name=m[1], address=bases[m[2]] + int(m[3] or "0", 0), line=i))
        for name, offset in re.findall(r"\b(DMA_\w+) = (0x[\da-fA-F]+|\d+)", line):
            fixed.append(dict(name=name, address=bases["BUS"] + int(offset, 0), line=i))
    return dict(revision=REV, registers=sorted(regs, key=lambda r: r["offset"]), mailbox=base,
                structs=structs, enums=enums, bases=bases, fixed=fixed)


if __name__ == "__main__":
    data = extract(sys.argv[1], Path(sys.argv[2]))
    (ROOT / "data/fw.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(len(data["registers"]), "channel registers,", len(data["fixed"]), "fixed HAL addresses,",
          data["structs"]["box_t"]["size"], "mailbox bytes")

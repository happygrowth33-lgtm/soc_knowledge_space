"""Read PVT claims from each exact Liberty input. Do not infer voltage from a filename."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def inspect(folder):
    kit = json.loads(Path(__file__).with_name('kit.json').read_text())
    rows = []
    for name, digest in sorted(kit.items()):
        if not name.endswith('.lib'):
            continue
        data = (folder/name).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError('Library mismatch ' + name)
        header = data[:16384].decode('ascii', errors='replace')
        def field(key):
            value, = re.findall(r'^\s*' + key + r'\s*:\s*([^;]+);', header, re.M)
            return value.strip()
        default = field('default_operating_conditions')
        voltage, temperature = float(field('nom_voltage')),float(field('nom_temperature'))
        rows.append(dict(file=name, sha256=digest, corner={'lib':'SS','ff':'FF'}[name.split('/')[0]],
                         nominal_v=voltage, nominal_c=temperature, default=default))
    return rows


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('flow',type=Path)
    print(json.dumps(inspect(cli.parse_args().flow), indent=2))

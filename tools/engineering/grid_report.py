"""Rebuild the compact grid record from the restored power directories and the catalogs."""
import argparse
import json
from pathlib import Path
import re
from .history import catalogs, require, sha, ENG
from .runner import expected


def collect(root, aligned=False):
    index = {rec['label']: {p: h for p, _, h in rec['members']}
             for rec in catalogs() if rec['label'].startswith('gds-')}
    rows = []
    for folder in sorted(root.iterdir()):
        label = ('gds-pvt-grid-' if aligned else 'gds-grid-') + folder.name
        if label not in index:
            continue
        build = 'gds-' + folder.name

        def read(name):
            data = (folder / name).read_bytes()
            require(sha(data) == index[label]['power/' + name], 'Unexpected bytes in ' + name)
            return data.decode()

        vcd = 'power/activity.vcd' in index[label]
        if vcd:
            log = read('sim.log')
            cases = re.findall(r'^DIR_CASE seed=(\w{4}) status=(\w{8})$', log, re.M)
            require(cases == expected()[:8] and 'GATE_PASS seeds=8 completions=512 ' in log,
                    'Different activity workload')
        for corner in ('ss', 'ff'):
            report = read(corner + '/power.rpt')
            grid = read(corner + '/ir.log')
            voltage = 0.63 if corner == 'ss' else (0.77 if aligned else 0.70)
            require(f'set_pdnsim_net_voltage -net VDD -voltage {voltage}' in read(corner + '/power.tcl'),
                    'Unexpected voltage')
            power, = re.findall(r'^Total\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)', report, re.M)
            require('[ERROR' not in grid and all('All shapes on net ' + n + ' are connected.' in grid
                    for n in ('VDD','VSS')), 'Disconnected grid')
            nets = re.findall(r'^Net\s+:\s+(VDD|VSS)$', grid, re.M)
            require(nets == ['VDD','VDD','VSS','VSS'], 'Unexpected power grid report order')
            drops = re.findall(r'Worstcase IR drop:\s*(\S+) V', grid)
            peaks = re.findall(r'Maximum current\s*:\s*(\S+) A', grid)
            require(len(drops) == len(peaks) == 2, 'Incomplete grid report')
            annotation = {}
            if vcd:
                annotation = dict(re.findall(r'^(\w+)\s+(\d+)$', read(corner + '/activity.rpt'), re.M))
            report_path = 'power/' + corner + '/'
            reports = {p: digest for p, digest in index[label].items() if p.startswith(report_path)}
            rows.append(dict(build=build, corner=corner.upper(), archive=label, voltage_v=voltage,
                             odb=index[build]['route/ss/routed.odb'],
                             spef=index[build]['route/' + corner + '/routed.spef'],
                             seeds=8 if vcd else 0, annotated=int(annotation['vcd']) if vcd else None,
                             unannotated=int(annotation['unannotated']) if vcd else None,
                             warning='STA-2402' if 'STA-2402' in report else None,
                             power_mw=[round(float(v)*1000, 10) for v in power],
                             drop_mv=[round(float(v)*1000, 8) for v in drops],
                             peak_ua=[round(float(v)*1e6, 8) for v in peaks], reports=reports))
    require(rows, 'Expected restored grid reports')
    return rows


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root', type=Path)
    cli.add_argument('--check', action='store_true')
    cli.add_argument('--aligned', action='store_true', help='Use the corrected 0.77 V FF inputs')
    args = cli.parse_args()
    record = ENG/'records'/('pvt-grid.json' if args.aligned else 'grid.json')
    data = json.dumps(collect(args.root, args.aligned), indent=2) + '\n'
    if args.check:
        require(data == record.read_text(), 'Grid summary is stale')
    else:
        record.write_text(data)

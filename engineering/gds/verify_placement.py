"""Check SREF transforms in the two HBF streams without depending on the writer."""
from pathlib import Path
import gzip
import hashlib
import json
import struct
import sys


def real8(b):
    sign = -1 if b[0] & 128 else 1
    return sign * int.from_bytes(b[1:], 'big') * 16 ** ((b[0] & 127) - 64) / 2**56


def inspect(path, digest, names):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('File hash mismatch')
    with gzip.open(path, 'rb') as stream:
        data = stream.read()
    first = data.index(b'\x00\x14\x03\x05') + 4
    dbu = real8(data[first+8:first+16]) * 1e6
    result = {}
    for parent, child, key in names:
        # A named cell definition and the SNAME record of each matching SREF.
        def name_record(kind, name):
            raw = name.encode()
            raw += bytes(len(raw) % 2)
            return struct.pack('>HBB',len(raw)+4,kind,6) + raw
        definition = name_record(6,parent)
        if data.count(definition) != 1:
            raise ValueError('Expected a unique cell ' + parent)
        start = data.index(definition) + len(definition)
        target = name_record(18,child)
        end = data.find(b'\x00\x04\x07\x00',start)
        if end == -1:
            raise ValueError('Incomplete cell ' + parent)
        result[key] = refs = []
        while True:
            pos = data.find(target, start, end)
            if pos == -1:
                break
            if data[pos-4:pos] != b'\x00\x04\x0a\x00':
                raise ValueError('Expected a single reference to ' + child)
            pos += len(target)
            ref = {'rotation':0,'reflect':False}
            while pos < end:
                length, kind, dtype = struct.unpack_from('>HBB', data, pos)
                if length < 4 or length % 2 or pos + length > end:
                    raise ValueError('Corrupt transform')
                raw = data[pos+4:pos+length]
                pos += length
                if kind == 17:
                    break
                if kind == 26:
                    ref['reflect'] = bool(int.from_bytes(raw,'big') & 0x8000)
                elif kind == 28:
                    ref['rotation'] = real8(raw)
                elif kind == 16:
                    ref['x'],ref['y'] = struct.unpack('>ii',raw)
                elif kind != 27 or real8(raw) != 1:
                    raise ValueError('Unsupported SREF record ' + str(kind))
            if kind != 17 or 'x' not in ref:
                raise ValueError('Incomplete placement')
            refs.append(ref)
            start = pos
        refs.sort(key=lambda r: (r['x'],r['y'],r['rotation'],r['reflect']))
    return {'dbu_um':dbu,'placements':result}


def compare(original, partial, report):
    info = json.loads(report.read_text())
    ch = 'hbf_base_die_ch'
    def targets(detail):
        return [(info['top'],ch,ch)] + [(ch, m['cell']+('_detail' if detail and m['replaced'] else '_M4_up'),
                                        m['cell']) for m in info['macros']]
    before = inspect(original,info['source'],targets(False))
    after = inspect(partial,info['sha256'],targets(True))
    if before != after:
        raise ValueError('A placement or unit changed')
    counts = {m['cell']:m['per_channel'] for m in info['macros']}
    counts[ch] = info['channels']
    if counts != {name:len(refs) for name,refs in after['placements'].items()}:
        raise ValueError('Unexpected reference count')
    return dict(after, sha256=info['sha256'], source=info['source'])


if __name__ == '__main__':
    print(json.dumps(compare(*map(Path,sys.argv[1:])),indent=2))

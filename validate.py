#!/usr/bin/env python3
"""Validate entry.png against the make.fun gate: PNG integrity, <=1024x1024, <=1 MiB."""
import struct, sys, zlib

def check(path):
    data = open(path, 'rb').read()
    n = len(data)
    assert data[:8] == b'\x89PNG\r\n\x1a\n', "not a PNG signature"
    off = 8; w = h = bd = ct = None; idat = b''; chunks = []; first_hdr = True
    while off < n:
        ln = struct.unpack('>I', data[off:off+4])[0]
        typ = data[off+4:off+8]
        body = data[off+8:off+8+ln]
        crc = struct.unpack('>I', data[off+8+ln:off+12+ln])[0]
        calc = zlib.crc32(typ + body) & 0xffffffff
        assert crc == calc, f"bad CRC in {typ!r}"
        chunks.append(typ.decode('latin1'))
        if typ == b'IHDR':
            w, h, bd, ct = struct.unpack('>IIBB', body[:10])
            assert first_hdr; first_hdr = False
        elif typ == b'IDAT':
            idat += body
        off += 12 + ln
    assert off == n, "trailing bytes after IEND"
    channels = {0:1, 2:3, 3:1, 4:2, 6:4}[ct]
    raw = zlib.decompress(idat)
    expect = h * (1 + w * channels * (bd // 8))
    assert len(raw) == expect, f"IDAT raw {len(raw)} != {expect}"
    print(f"file          : {path}")
    print(f"bytes         : {n} (<= 1048576: {n <= 1048576})")
    print(f"dimensions    : {w}x{h} (<= 1024x1024: {w<=1024 and h<=1024})")
    print(f"bit depth/ct  : {bd}/{ct}  channels={channels}")
    print(f"chunks        : {chunks}")
    print(f"IDAT raw bytes: {len(raw)} OK  (all {len(chunks)-2} data chunks CRC-valid)")
    assert n <= 1048576 and w <= 1024 and h <= 1024
    print("RESULT        : PASS")

if __name__ == '__main__':
    check(sys.argv[1] if len(sys.argv) > 1 else 'entry.png')

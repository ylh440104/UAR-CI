#!/usr/bin/env python3
import struct, urllib.request, zlib, gzip

URL = "https://dl.google.com/android/repository/sys-img/android/arm64-v8a-35_r02.zip"
WANT = "arm64-v8a/kernel-ranchu"


def fetch(a, b):
    req = urllib.request.Request(URL, headers={"Range": "bytes=%d-%d" % (a, b)})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


def main():
    req = urllib.request.Request(URL, method="HEAD")
    with urllib.request.urlopen(req, timeout=60) as r:
        size = int(r.headers["Content-Length"])
    tail = fetch(size - 262144, size - 1)
    i = tail.rfind(b"PK\x05\x06")
    cd_size, cd_off = struct.unpack("<II", tail[i + 12:i + 20])
    cd = fetch(cd_off, cd_off + cd_size - 1)
    pos = 0
    while pos + 46 <= len(cd) and cd[pos:pos + 4] == b"PK\x01\x02":
        method = struct.unpack("<H", cd[pos + 10:pos + 12])[0]
        csize = struct.unpack("<I", cd[pos + 20:pos + 24])[0]
        nl, el, xl = struct.unpack("<HHH", cd[pos + 28:pos + 34])
        lho = struct.unpack("<I", cd[pos + 42:pos + 46])[0]
        name = cd[pos + 46:pos + 46 + nl].decode()
        if name == WANT:
            lh = fetch(lho, lho + 29)
            nl2, el2 = struct.unpack("<HH", lh[26:30])
            start = lho + 30 + nl2 + el2
            data = fetch(start, start + csize - 1)
            if method == 8:
                raw = zlib.decompress(data, -15)
            else:
                raw = data
            if raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            open("kernel.Image", "wb").write(raw)
            print("kernel.Image", len(raw))
            return
        pos += 46 + nl + el + xl
    raise SystemExit("entry not found")


main()

import zlib, struct, sys
src, out, x0, y0, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
raw = open(src, "rb").read(); pos = 8; idat = b""
while pos < len(raw):
    L = struct.unpack(">I", raw[pos:pos+4])[0]; t = raw[pos+4:pos+8]
    if t == b"IHDR": W = struct.unpack(">I", raw[pos+8:pos+12])[0]
    if t == b"IDAT": idat += raw[pos+8:pos+8+L]
    pos += 12 + L
d = zlib.decompress(idat); st = W*4 + 1   # filter 0 rows
def chunk(t, dd): return struct.pack(">I", len(dd)) + t + dd + struct.pack(">I", zlib.crc32(t + dd) & 0xFFFFFFFF)
rows = bytearray()
for j in range(y0 + 1008, y0 + 1008 + n):
    rows.append(0); o = j*st + 1
    for i in range(x0 + 1008, x0 + 1008 + n): rows += d[o + i*4:o + i*4 + 3]
open(out, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(bytes(rows))) + chunk(b"IEND", b""))

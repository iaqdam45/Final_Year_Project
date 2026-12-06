import zlib, struct, math, sys
SRC = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh/T_HV_Heightmap.png"
DST = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/T_HV_Heightmap.png"
raw = open(SRC, "rb").read(); pos = 8; idat = b""; W = H = 0
while pos < len(raw):
    L = struct.unpack(">I", raw[pos:pos+4])[0]; t = raw[pos+4:pos+8]; d = raw[pos+8:pos+8+L]
    if t == b"IHDR": W, H, bd, ct = struct.unpack(">IIBB", d[:10]); print("png", W, H, bd, ct)
    if t == b"IDAT": idat += d
    pos += 12 + L
data = bytearray(zlib.decompress(idat)); bpp = 4; stride = W*bpp
rows = []; prev = bytearray(stride)
for j in range(H):
    ft = data[j*(stride+1)]; line = bytearray(data[j*(stride+1)+1:(j+1)*(stride+1)])
    if ft == 1:
        for i in range(bpp, stride): line[i] = (line[i] + line[i-bpp]) & 255
    elif ft == 2:
        for i in range(stride): line[i] = (line[i] + prev[i]) & 255
    elif ft == 3:
        for i in range(stride): line[i] = (line[i] + ((line[i-bpp] if i >= bpp else 0) + prev[i]) // 2) & 255
    elif ft == 4:
        for i in range(stride):
            a = line[i-bpp] if i >= bpp else 0; b = prev[i]; c = prev[i-bpp] if i >= bpp else 0
            p = a + b - c; pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
            line[i] = (line[i] + (a if pa <= pb and pa <= pc else (b if pb <= pc else c))) & 255
    rows.append(line); prev = line
HALF = (W - 1)//2
A, B = (389.5, 121.0), (404.5, 116.6)          # ledge centreline across the crumbling section (m)
DEPTH, HW, FEATHER = 6.0, 2.2, 1.5
ch = 0
for J in range(int(110 + HALF), int(128 + HALF)):
    for I in range(int(385 + HALF), int(409 + HALF)):
        x, y = I - HALF, J - HALF
        dx, dy = B[0]-A[0], B[1]-A[1]; Ls = dx*dx + dy*dy
        t = max(0.0, min(1.0, ((x-A[0])*dx + (y-A[1])*dy)/Ls))
        d = math.hypot(x - (A[0]+t*dx), y - (A[1]+t*dy))
        along = min(t, 1-t) * math.sqrt(Ls)           # metres from either end of the section
        w = max(0.0, min(1.0, (HW + FEATHER - d)/FEATHER)) * max(0.0, min(1.0, along/1.0))
        if w <= 0: continue
        line = rows[J]; v = line[I*4]*256 + line[I*4+1]
        v2 = max(0, int(round(v - DEPTH*32*w)))
        line[I*4], line[I*4+1] = v2 >> 8, v2 & 255; ch += 1
print("changed px", ch)
out = bytearray()
for r in rows: out += b"\x00" + r
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
with open(DST, "wb") as f:
    f.write(b"\x89PNG\r\n\x1a\n"); f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)))
    f.write(chunk(b"IDAT", zlib.compress(bytes(out), 6))); f.write(chunk(b"IEND", b""))
print("written")

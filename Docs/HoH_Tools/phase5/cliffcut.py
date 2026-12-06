import zlib, struct, math, sys, json
SRC = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/T_HV_Heightmap.png"
DST = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/T_HV_Heightmap.png"
raw = open(SRC, "rb").read(); pos = 8; idat = b""
while pos < len(raw):
    L = struct.unpack(">I", raw[pos:pos+4])[0]; t = raw[pos+4:pos+8]; d = raw[pos+8:pos+8+L]
    if t == b"IHDR": W, H, bd, ct = struct.unpack(">IIBB", d[:10])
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
def getv(x, y): I, J = int(round(x + HALF)), int(round(y + HALF)); l = rows[J]; return l[I*4]*256 + l[I*4+1]
def setv(x, y, v): I, J = int(round(x + HALF)), int(round(y + HALF)); l = rows[J]; v = max(0, min(65535, int(round(v)))); l[I*4], l[I*4+1] = v >> 8, v & 255
P = [(112, 118, 63), (140, 122, 64), (250, 142, 72), (330, 138, 80), (400, 118, 90), (470, 92, 100), (560, 50, 110)]
# calibrate: value -> metres using the (250,142) floor = 72
Z0 = 72.0 - getv(250, 142)/32.0
def zv(z): return (z - Z0)*32.0
print("calib Z0", Z0, "check (330,138)", getv(330, 138)/32 + Z0, "(470,92)", getv(470, 92)/32 + Z0)
segs = []; acc = 0
for a, b in zip(P, P[1:]):
    L = math.dist(a[:2], b[:2]); segs.append((a, b, L, acc)); acc += L
TOT = acc
def nearest(x, y):
    best = None
    for a, b, L, s0 in segs:
        dx, dy = (b[0]-a[0])/L, (b[1]-a[1])/L; t = max(0.0, min(L, (x-a[0])*dx + (y-a[1])*dy))
        qx, qy = a[0] + dx*t, a[1] + dy*t; d = math.hypot(x-qx, y-qy)
        if best is None or d < best[0]:
            sd = (x-qx)*(-dy) + (y-qy)*dx           # + = outer (south) side
            best = (d, sd, s0 + t, a[2] + (b[2]-a[2])*t/L, -dy, dx, qx, qy)
    return best
orig = {}
def ss(e0, e1, x): t = max(0.0, min(1.0, (x-e0)/(e1-e0))); return t*t*(3-2*t)
changed = 0
for y in range(10, 190):
    for x in range(100, 575):
        d, sd, s, pz, nx, ny, qx, qy = nearest(x, y)
        if d > 33: continue
        cur = getv(x, y); new = cur
        crumble = 386 <= qx <= 408
        # floor
        if -1.0 <= sd <= 1.3 and not crumble and s > 4:
            new = zv(pz)
        # outer drop
        w_along = ss(40, 75, s) * (1 - ss(TOT - 70, TOT - 30, s))
        if sd > 1.3 and w_along > 0:
            zfar = getv(qx + nx*34, qy + ny*34)/32.0 + Z0
            target = max(pz - 3.0*(sd - 1.3), zfar - 1.0)
            w = w_along * (1 - ss(26, 32, sd))
            tv = zv(target)
            if tv < cur: new = cur + (tv - cur)*w
        if new != cur: setv(x, y, new); changed += 1
print("changed px", changed, "path length", round(TOT))
for s_x, s_y in ((250, 142), (330, 138), (400, 118), (446, 101)):
    d, sd, s, pz, nx, ny, qx, qy = nearest(s_x, s_y)
    print((s_x, s_y), " ".join("%+d:%.1f" % (o, getv(s_x + nx*o, s_y + ny*o)/32 + Z0) for o in (-4, -2, -1, 0, 1, 2, 4, 8, 15, 30)))
out = bytearray()
for r in rows: out += b"\x00" + r
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
with open(DST, "wb") as f:
    f.write(b"\x89PNG\r\n\x1a\n"); f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)))
    f.write(chunk(b"IDAT", zlib.compress(bytes(out), 6))); f.write(chunk(b"IEND", b""))
print("written")

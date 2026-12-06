# T_HV_MaskC (2048 px, 1 px = 1 m, pixel i = x + 1008): R = no-foliage (structures + paths + plazas), G = settled zone (thin grass),
# B = path-edge band (edge clutter). A = 255.
import json, math, zlib, struct, sys, importlib.util
S = sys.argv[1]; R = 2048
spec = importlib.util.spec_from_file_location("gv", sys.argv[2]); src = open(sys.argv[2]).read()
ns = {}; exec(src[src.index("PATHS = {"):src.index("# Valley zones")], ns)
PATHS, PW, PLAT = ns["PATHS"], ns["PW"], ns["PLAT"]
CH = {c: bytearray(R*R) for c in "RGB"}
def put(c, i, j, v):
    if 0 <= i < R and 0 <= j < R:
        k = j*R + i; v = int(255*max(0.0, min(1.0, v)))
        if v > CH[c][k]: CH[c][k] = v
def P(x): return int(round(x + 1008))
def ss(a, b, x): t = max(0.0, min(1.0, (x - a)/(b - a))); return t*t*(3 - 2*t)
def segd(x, y, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; L = dx*dx + dy*dy; t = max(0, min(1, ((x-a[0])*dx + (y-a[1])*dy)/L)); return math.hypot(x-a[0]-dx*t, y-a[1]-dy*t)
# paths
for n, pts in PATHS.items():
    hw = PW[n][0]/2; pad = hw + 4.0
    for a, b in zip(pts, pts[1:]):
        for j in range(P(min(a[1], b[1]) - pad), P(max(a[1], b[1]) + pad) + 1):
            for i in range(P(min(a[0], b[0]) - pad), P(max(a[0], b[0]) + pad) + 1):
                d = segd(i - 1008, j - 1008, a, b)
                put("R", i, j, 1 - ss(hw + 0.8, hw + 2.0, d))
                put("B", i, j, ss(hw + 1.2, hw + 1.8, d) * (1 - ss(hw + 3.0, hw + 4.0, d)))
# built platforms (not the forest clearing / start / stash)
for n, kind, p, z, sh in PLAT:
    if n in ("start", "forest_clear", "stash", "clearing"): continue
    if kind == "disc":
        cx, cy, r = p
        for j in range(P(cy - r - 3), P(cy + r + 3) + 1):
            for i in range(P(cx - r - 3), P(cx + r + 3) + 1):
                put("R", i, j, 1 - ss(r, r + 2.0, math.hypot(i - 1008 - cx, j - 1008 - cy)))
    else:
        cx, cy, hx, hy = p
        for j in range(P(cy - hy - 3), P(cy + hy + 3) + 1):
            for i in range(P(cx - hx - 3), P(cx + hx + 3) + 1):
                d = max(abs(i - 1008 - cx) - hx, abs(j - 1008 - cy) - hy)
                put("R", i, j, 1 - ss(0, 2.0, d))
# structure footprints (oriented boxes)
FP = json.load(open(S + "/footprints.json"))
def obox(c, cx, cy, yaw, ex, ey, m0, m1, v=1.0):
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); r = math.hypot(ex, ey) + m1 + 1
    for j in range(P(cy - r), P(cy + r) + 1):
        for i in range(P(cx - r), P(cx + r) + 1):
            dx, dy = i - 1008 - cx, j - 1008 - cy; lx = abs(dx*ca + dy*sa) - ex; ly = abs(-dx*sa + dy*ca) - ey
            d = max(lx, ly); put(c, i, j, v*(1 - ss(m0, m1, d)))
for cx, cy, yaw, ex, ey, zmin, zmax, f in FP:
    small = ex*ey < 0.3
    obox("R", cx, cy, yaw, ex, ey, 0.2 if small else 0.5, 0.8 if small else 1.6)
    if f.startswith(("Env/Village/Houses", "Env/Village/Annexes", "Env/Village/Walls", "Env/Village/Props", "Env/Warehouse", "Env/Village/EastGate")):
        obox("G", cx, cy, yaw, ex, ey, 3.0, 9.0)
def png(path, data4):
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    raw = bytearray()
    for j in range(R):
        raw.append(0); o = j*R
        for i in range(R): raw += bytes((data4[0][o+i], data4[1][o+i], data4[2][o+i], 255))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n"); f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", R, R, 8, 6, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(bytes(raw), 6))); f.write(chunk(b"IEND", b""))
png(S + "/T_HV_MaskC.png", (CH["R"], CH["G"], CH["B"]))
# preview 1024 around the playable area
print("R coverage %.1f%%  G %.1f%%  B %.1f%%" % tuple(100*sum(1 for v in CH[c] if v > 127)/(R*R) for c in "RGB"))

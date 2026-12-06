# Phase 6 scatter: reads terrain + masks, writes placements.json (x, y in m; editor snaps z by trace).
import json, math, random, sys, os, array, zlib, struct
S = sys.argv[1]; DOCS = sys.argv[2]; HOH = sys.argv[3]
sys.path.insert(0, S + "/p6"); from pv import load
def cached(name, path, ch):
    fn = S + "/p6/cache_%s.bin" % name
    if os.path.exists(fn): a = array.array("H"); a.frombytes(open(fn, "rb").read()); return a
    rows, bpp = load(path); W = len(rows[0])//bpp; a = array.array("H", [0])*(W*len(rows))
    for j, r in enumerate(rows):
        o = j*W
        for i in range(W): a[o+i] = r[i*bpp]*256 + r[i*bpp+1] if ch == "h16" else r[i*bpp + "RGBA".index(ch[0])]*256 + r[i*bpp + "RGBA".index(ch[1])] if len(ch) == 2 else 0
    open(fn, "wb").write(a.tobytes()); return a
# heightmap 2017 px, pixel i = x + 1008
HM = cached("hm", DOCS + "/T_HV_Heightmap_phase5.png", "h16"); HW = 2017
def mask_pair(name, path):   # packs two channels per call: store RGBA as two arrays
    fn = S + "/p6/cache_%s.bin" % name
    if os.path.exists(fn): b = bytearray(open(fn, "rb").read()); return b
    rows, bpp = load(path); b = bytearray()
    for r in rows: b += bytes(r)
    open(fn, "wb").write(b); return b
MA = mask_pair("ma", HOH + "/T_HV_MaskA.png"); MB = mask_pair("mb", HOH + "/T_HV_MaskB.png"); MC = mask_pair("mc", S + "/p6/T_HV_MaskC.png")
def mk(buf, x, y, c):
    i, j = int(round(x + 1008)), int(round(y + 1008))
    if not (0 <= i < 2048 and 0 <= j < 2048): return 255
    return buf[(j*2048 + i)*4 + c]
Z0 = float(sys.argv[4]) if len(sys.argv) > 4 else -1024.0
def z(x, y):
    i, j = min(HW-1, max(0, int(round(x + 1008)))), min(HW-1, max(0, int(round(y + 1008)))); return HM[j*HW + i]/32.0 + Z0
def slope(x, y):
    gx = z(x+1, y) - z(x-1, y); gy = z(x, y+1) - z(x, y-1); return math.degrees(math.atan(math.hypot(gx, gy)/2))
def h(i, j, s): return ((i*73856093) ^ (j*19349663) ^ (s*83492791)) % 1000003 / 1000003.0
def vnoise(x, y, s):
    i, j = math.floor(x), math.floor(y); fx, fy = x - i, y - j; fx, fy = fx*fx*(3-2*fx), fy*fy*(3-2*fy)
    a, b, c, d = h(i, j, s), h(i+1, j, s), h(i, j+1, s), h(i+1, j+1, s)
    return a + (b-a)*fx + (c-a)*fy + (a - b - c + d)*fx*fy
src = open(DOCS + "/gen_valley.py").read(); ns = {}; exec(src[src.index("PATHS = {"):src.index("# Valley zones")], ns)
PATHS, PW = ns["PATHS"], ns["PW"]
SEGS = [(a[:2], b[:2], PW[n][0]/2) for n, pts in PATHS.items() for a, b in zip(pts, pts[1:])]
def segd(x, y, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; L = dx*dx + dy*dy; t = max(0, min(1, ((x-a[0])*dx + (y-a[1])*dy)/L)); return math.hypot(x-a[0]-dx*t, y-a[1]-dy*t)
def path_clear(x, y):   # metres beyond the path's half width (negative = on the path)
    return min(segd(x, y, a, b) - hw for a, b, hw in SEGS)
TR = json.load(open(S + "/p6/trees.json")); GRID = {}
def addg(x, y, r):
    GRID.setdefault((int(x//10), int(y//10)), []).append((x, y, r))
for f, pts in TR.items():
    for x, y in pts: addg(x, y, 3.0 if "Forest" in f or "Dark" in f else 2.5)
FP = json.load(open(S + "/p6/footprints.json"))
for cx, cy, yaw, ex, ey, zmin, zmax, f in FP:
    if "Rock" in f or "Outcrop" in f or "Wall" in f or "Scree" in f or "Gorge" in f or "Cairn" in f: addg(cx, cy, max(ex, ey) + 0.5)
def free(x, y, r):
    i, j = int(x//10), int(y//10)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            for px, py, pr in GRID.get((i+di, j+dj), ()):
                if math.hypot(px-x, py-y) < pr + r: return False
    return True
R = random.Random(606); OUT = {}; ACT = {"poplar": [], "orchard": []}
def put(ft, x, y, size, r, **k):
    gx = (z(x+1.5, y) - z(x-1.5, y))/3.0; gy = (z(x, y+1.5) - z(x, y-1.5))/3.0
    OUT.setdefault(ft, []).append([round(x, 2), round(y, 2), round(R.uniform(0, 360), 1), round(size, 3)] + [k.get("tilt", 6), k.get("sink", 0.0), k.get("align", 0), round(gx, 3), round(gy, 3)])
    addg(x, y, r)
def base_ok(x, y, need_clear=1.5):
    if abs(x) > 990 or abs(y) > 990: return False
    if mk(MC, x, y, 0) > 30 or mk(MA, x, y, 0) > 40 or mk(MA, x, y, 2) > 80: return False
    return path_clear(x, y) > need_clear
dark = lambda x, y: mk(MB, x, y, 2) > 90
field = lambda x, y: mk(MA, x, y, 1) > 90
settled = lambda x, y: mk(MC, x, y, 1) > 40
# ---------- 1. slope trees and shrubs (junipers = small dark pines; elderberry shrubs; a few golden aspens low down) ----------
n1 = 0; x = -985.0
while x < 985:
    y = -985.0
    while y < 985:
        px, py = x + R.uniform(-3, 3), y + R.uniform(-3, 3); y += 6.5
        if n1 > 14000: break
        zz = z(px, py); sl = slope(px, py)
        if not (6 <= sl <= 40) or zz < 8: continue
        if not base_ok(px, py, 2.5) or dark(px, py) or field(px, py) or settled(px, py): continue
        hf = 1.0 if zz < 140 else (0.15 + 0.85*(250 - zz)/110 if zz < 250 else (0.04 if zz < 320 else 0.0))
        grove = max(0.0, min(1.0, vnoise(px/55, py/55, 3)*2.0 - 0.3))
        p = 0.85*hf*grove*(1.0 if sl > 12 else 0.5)
        if R.random() > p: continue
        k = R.random()
        if k < 0.42 and free(px, py, 2.5): put("Juniper", px, py, R.uniform(0.16, 0.36), 2.0, tilt=4, sink=0.25); n1 += 1
        elif k < 0.85 and free(px, py, 1.2): put("Shrub", px, py, R.uniform(1.1, 2.3), 1.0, tilt=8, sink=0.05, align=1); n1 += 1
        elif zz < 150 and free(px, py, 3.0): put("SlopeAspen", px, py, R.uniform(0.55, 0.85), 2.5, tilt=2, sink=0.3); n1 += 1
    x += 6.5
print("slope vegetation", n1)
# ---------- 2. boulder fields on slopes (big rocks block) ----------
nb = 0; centres = 0; tries = 0
BIG = ["Boulder_yickafjr", "Boulder_yh4ncfz", "Boulder_yidvbd0", "Boulder_b01", "Boulder_lime"]
while centres < 90 and tries < 20000:
    tries += 1; cx, cy = R.uniform(-950, 950), R.uniform(-950, 950)
    sl = slope(cx, cy)
    if not (14 <= sl <= 38) or z(cx, cy) < 15 or not base_ok(cx, cy, 8) or field(cx, cy) or settled(cx, cy): continue
    centres += 1; rad = R.uniform(7, 18); k = R.randint(5, 13); drk = dark(cx, cy)
    for _ in range(k):
        a = R.uniform(0, 6.283); d = rad*math.sqrt(R.random()); px, py = cx + d*math.cos(a), cy + d*math.sin(a)
        size = R.choice([R.uniform(1.2, 2.5), R.uniform(2.0, 4.0), R.uniform(3.5, 6.0)])
        if not base_ok(px, py, 3.0 + size/2) or slope(px, py) > 42 or not free(px, py, size/2): continue
        put(R.choice(BIG) + ("_Dark" if drk else ""), px, py, size, size/2, tilt=14, sink=0.25); nb += 1
print("boulder fields", centres, "rocks", nb)
# ---------- 3. scree at cliff bases (small, no collision) ----------
ns_ = 0; x = -985.0
while x < 985:
    y = -985.0
    while y < 985:
        px, py = x + R.uniform(-1.4, 1.4), y + R.uniform(-1.4, 1.4); y += 3.0
        if ns_ > 40000: break
        sl = slope(px, py)
        if not (16 <= sl <= 40): continue
        zz = z(px, py); steep = False
        for a in range(0, 360, 45):
            for d in (5, 9, 14):
                qx, qy = px + d*math.cos(math.radians(a)), py + d*math.sin(math.radians(a))
                if z(qx, qy) > zz + 2 and slope(qx, qy) > 50: steep = True; break
            if steep: break
        scr = mk(MA, px, py, 3) > 120
        if not (steep or scr): continue
        if R.random() > (0.3 if steep else 0.15) or not base_ok(px, py, 1.0): continue
        for _ in range(R.randint(1, 3)):
            qx, qy = px + R.uniform(-1.2, 1.2), py + R.uniform(-1.2, 1.2)
            t = R.random(); drk = dark(qx, qy)
            if t < 0.5: put("Scree_Volcanic" + ("_Dark" if drk else ""), qx, qy, R.uniform(0.25, 0.9), 0.0, tilt=25, sink=0.05)
            elif t < 0.8: put("Scree_Stone", qx, qy, R.uniform(0.2, 0.7), 0.0, tilt=25, sink=0.03)
            else: put("Scree_Slab" + ("_Dark" if drk else ""), qx, qy, R.uniform(0.6, 1.4), 0.0, tilt=10, sink=0.03, align=1)
            ns_ += 1
    x += 3.0
print("scree", ns_)
# ---------- 4. dark valley: dead twisted trees, fallen logs, twigs, ash stones ----------
nd = 0; x = 440.0
while x < 990:
    y = -990.0
    while y < 60:
        px, py = x + R.uniform(-3, 3), y + R.uniform(-3, 3); y += 6.0
        if not dark(px, py) or not base_ok(px, py, 2.0): continue
        sl = slope(px, py)
        if sl > 42: continue
        r = R.random(); cl = max(0.0, min(1.0, vnoise(px/40, py/40, 9)*1.8 - 0.3))
        if r < 0.10*cl and free(px, py, 3.0): put("DeadTree", px, py, R.uniform(0.06, 0.13), 3.0, tilt=6, sink=0.2); nd += 1
        elif r < 0.14 and sl < 25 and free(px, py, 2.5): put("DeadLog", px, py, R.uniform(0.7, 1.3), 2.0, tilt=4, sink=0.15, align=1); nd += 1
        elif r < 0.30 and sl < 30: put("Twigs", px, py, R.uniform(0.25, 0.5), 0.0, tilt=3, sink=0.02, align=1); nd += 1
        elif r < 0.45: put("Scree_Volcanic_Dark", px, py, R.uniform(0.3, 1.0), 0.0, tilt=20, sink=0.05); nd += 1
    x += 6.0
print("dark valley", nd)
# ---------- 5. poplar rows along village approach paths + orchards around the village (actors) ----------
def row(name, side, z_max=200, spacing=6.5, off=3.5):
    pts = PATHS[name]; hw = PW[name][0]/2; n = 0
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a[:2], b[:2]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L; nx, ny = -uy*side, ux*side; t = 3.0
        while t < L - 3:
            t += spacing + R.uniform(-0.8, 0.8); ok = False
            for o in (off, off + 2.0, off + 4.0, off + 6.0):
                px, py = a[0] + ux*t + nx*(hw + o), a[1] + uy*t + ny*(hw + o)
                if z(px, py) > z_max or slope(px, py) > 30 or mk(MC, px, py, 0) > 20 or mk(MA, px, py, 2) > 60 or not free(px, py, 2.5) or path_clear(px, py) < 2.5: continue
                ok = True; break
            if not ok: continue
            ACT["poplar"].append([round(px, 2), round(py, 2), round(R.uniform(0, 360)), round(R.uniform(0.85, 1.1), 3)]); addg(px, py, 2.5); n += 1
    return n
print("poplars", row("start_b", 1), row("start_b", -1, spacing=9), row("north", 1), row("north", -1), row("forest_in", 1, z_max=100), row("forest_in", -1, z_max=95), row("side_SW", -1), row("side_SW", 1), row("street_E", 1, off=4.5), row("trail_in", -1))
no = 0
for cx, cy, r0 in ((-10, 60, 40), (40, 180, 35), (-160, 250, 40), (-200, 150, 30), (60, 260, 30)):
    for _ in range(140):
        a = R.uniform(0, 6.283); d = r0*math.sqrt(R.random()); px, py = cx + d*math.cos(a), cy + d*math.sin(a)
        if slope(px, py) > 14 or mk(MC, px, py, 0) > 20 or mk(MA, px, py, 0) > 30 or mk(MA, px, py, 2) > 60 or path_clear(px, py) < 3 or not free(px, py, 3.2): continue
        ACT["orchard"].append([round(px, 2), round(py, 2), round(R.uniform(0, 360)), round(R.uniform(0.06, 0.085), 4)]); addg(px, py, 3.2); no += 1
print("orchard trees", no)
json.dump({"foliage": OUT, "actors": ACT}, open(S + "/p6/placements.json", "w"))
print({k: len(v) for k, v in OUT.items()})

# L_HunzaValley heightmap generator (pure Python, no numpy).
# Output: 2017x2017 RGBA8 PNG, R = high byte, G = low byte of the uint16 landscape height.
# Landscape: scale (100,100,400), actor at (-100800,-100800,0) -> 1 m per vertex, 32 units per metre, 32768 = 0 m.
# Coordinates in metres from the landscape centre, +X east, +Y south (Unreal). River surface ~0 m at the village.
import math, struct, zlib, sys, time, json, array, random

N = 2017
HALF = 1008.0
MSTEP = 4                    # macro grid step (m)
NM = (N - 1) // MSTEP + 1    # 505
OUT = sys.argv[1] if len(sys.argv) > 1 else "T_HV_Heightmap.png"
PREV = sys.argv[2] if len(sys.argv) > 2 else "hv_preview.png"
T0 = time.time()
def log(*a): print("[%5.1fs]" % (time.time() - T0), *a, flush=True)

# ---------------------------------------------------------------- noise
def h2(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 2147483647) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
def vnoise(x, y, seed):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = h2(ix, iy, seed), h2(ix + 1, iy, seed)
    c, d = h2(ix, iy + 1, seed), h2(ix + 1, iy + 1, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy
def fbm(x, y, octaves, seed):
    t, a, f, nrm = 0.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        t += vnoise(x * f, y * f, seed + o) * a
        nrm += a; a *= 0.5; f *= 2.07
    return t / nrm
def ridged(x, y, octaves, seed, p=2.0):
    total, amp, freq, weight, norm = 0.0, 1.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        n = 1.0 - abs(vnoise(x * freq, y * freq, seed + o) * 2.0 - 1.0)
        n = (n ** p) * weight
        weight = min(1.0, max(0.0, n * 2.0))
        total += n * amp; norm += amp
        amp *= 0.5; freq *= 2.03
    return total / norm
def ss(e0, e1, x):
    t = (x - e0) / (e1 - e0)
    t = 0.0 if t < 0 else (1.0 if t > 1 else t)
    return t * t * (3 - 2 * t)
def smin(a, b, k):
    h = max(k - abs(a - b), 0.0) / k
    return min(a, b) - h * h * k * 0.25
def lerp(a, b, t): return a + (b - a) * t

# ---------------------------------------------------------------- geometry
def seg_dt(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
    qx, qy = ax + dx * t, ay + dy * t
    return math.hypot(px - qx, py - qy), t
def poly_dist_z(px, py, pts):
    """pts: [(x,y,z)...] -> (distance, z at closest point)"""
    best, bz = 1e18, 0.0
    for a, b in zip(pts, pts[1:]):
        d, t = seg_dt(px, py, a[0], a[1], b[0], b[1])
        if d < best: best, bz = d, a[2] + (b[2] - a[2]) * t
    return best, bz
def inpoly(x, y, pg):
    c = False
    n = len(pg)
    for i in range(n):
        x1, y1 = pg[i][0], pg[i][1]; x2, y2 = pg[(i + 1) % n][0], pg[(i + 1) % n][1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def poly_sdf(x, y, pg):
    d = 1e18
    n = len(pg)
    for i in range(n):
        a, b = pg[i], pg[(i + 1) % n]
        dd, _ = seg_dt(x, y, a[0], a[1], b[0], b[1])
        if dd < d: d = dd
    return -d if inpoly(x, y, pg) else d
def plen(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))

# ---------------------------------------------------------------- layout
RIVER = [(-1100, 625), (-600, 565), (-200, 525), (100, 490), (220, 452), (320, 395), (500, 250), (750, 125), (1100, 50)]
def zr(x): return 7.0 + 0.0129 * x                 # water surface (m), river flows west
def river_y(x):
    for a, b in zip(RIVER, RIVER[1:]):
        if a[0] <= x <= b[0]:
            t = (x - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * t
    return RIVER[-1][1]
RIVER3 = [(x, y, zr(x)) for x, y in RIVER]

def fan_F(x, y): return 80.0 - 0.097 * y - 0.03 * (x + 80.0)
FACE = [(240, 58), (200, 70), (168, 92), (118, 110), (70, 126), (22, 146), (-38, 166), (-98, 190), (-160, 205), (-260, 230)]
def face_F(x, y):
    if y >= FACE[0][0]: return FACE[0][1]
    for a, b in zip(FACE, FACE[1:]):
        if b[0] <= y <= a[0]:
            t = (a[0] - y) / (a[0] - b[0]); return a[1] + (b[1] - a[1]) * t
    return FACE[-1][1]

# Paths: (name, [(x,y,z)], flat width m, shoulder m, carve)
PATHS = {
 "start_a":   [(250, 600, 38), (200, 545, 26), (172, 522, 21), (168, 507, 18)],
 "start_b":   [(152, 438, 17), (110, 405, 27), (60, 372, 38), (0, 330, 46)],
 "entr_ctr":  [(0, 330, 46), (-30, 250, 54), (-80, 160, 64)],
 "street_E":  [(-80, 160, 64), (20, 140, 64), (112, 118, 63)],
 "side_SW":   [(-80, 160, 64), (-130, 205, 61), (-180, 250, 57)],
 "warehouse": [(-80, 160, 64), (-140, 120, 72), (-190, 90, 79), (-222, 62, 84)],
 "north":     [(-80, 160, 64), (-70, 90, 71), (-60, 28, 77)],
 "forest_in": [(-60, 28, 77), (-50, -40, 88), (-30, -100, 100), (-20, -150, 108)],
 "forest":    [(-20, -150, 108), (15, -205, 113), (35, -245, 117), (85, -290, 123), (112, -338, 128), (88, -382, 132),
               (40, -405, 135), (-8, -410, 136), (-50, -378, 133), (-68, -325, 128), (-62, -262, 121), (-45, -205, 114), (-20, -150, 108)],
 "stash":     [(-57, -356, 131), (-95, -390, 136), (-130, -420, 140)],
 "trail_in":  [(-80, 160, 64), (-140, 180, 63), (-200, 190, 62)],
 "trail":     [(-200, 190, 62), (-330, 212, 64), (-450, 200, 70), (-600, 168, 92), (-490, 118, 110), (-610, 70, 126),
               (-500, 22, 146), (-590, -38, 166), (-480, -98, 190), (-380, -120, 200)],
 "descent":   [(-380, -120, 200), (-330, -80, 178), (-290, -40, 150), (-250, 0, 118), (-215, 40, 84)],
 "fort":      [(-130, 30, 82), (-150, -40, 104), (-170, -92, 126)],
 "cliff":     [(112, 118, 63), (140, 122, 64), (250, 142, 72), (330, 138, 80), (400, 118, 90), (470, 92, 100), (560, 50, 110)],
 "gorge":     [(560, 50, 110), (592, -58, 116), (612, -135, 122), (645, -212, 108), (672, -275, 96)],
 "to_gate":   [(672, -275, 96), (712, -355, 101), (737, -394, 104), (752, -418, 104)],
 "gate_pass": [(752, -425, 104), (767, -475, 102), (782, -498, 100)],
}
# per-path width / shoulder
PW = {"start_a": (4, 8), "start_b": (4, 8), "entr_ctr": (5, 8), "street_E": (6, 6), "side_SW": (3.5, 5), "warehouse": (4, 7),
      "north": (4, 6), "forest_in": (4, 10), "forest": (3.5, 10), "stash": (2.5, 8), "trail_in": (4, 6), "trail": (3.5, 10),
      "descent": (3.0, 8), "fort": (3, 9), "cliff": (2.4, 2.5), "gorge": (5, 3), "to_gate": (5, 4), "gate_pass": (6, 2)}
# flat platforms: (name, kind, params, z, shoulder)
PLAT = [
 ("start", "disc", (250, 600, 7), 38, 8), ("square", "disc", (-80, 160, 20), 64, 10), ("karim", "disc", (-112, 112, 10), 69, 6),
 ("warehouse", "disc", (-222, 62, 22), 84, 8), ("hut", "disc", (-380, -120, 22), 200, 6), ("fort", "disc", (-170, -92, 22), 126, 6),
 ("shelter1", "disc", (-475, 195, 6), 72, 4), ("shelter2", "disc", (-517, 107, 6), 112, 4), ("shelter3", "disc", (-548, -10, 6), 156, 4),
 ("forest_clear", "disc", (94, -371, 10), 131, 6), ("stash", "disc", (-130, -420, 5), 140, 5),
 ("shrine", "disc", (560, 50, 18), 110, 3), ("clearing", "disc", (672, -275, 19), 96, 3),
 ("plaza", "rect", (752, -412, 47, 17), 104, 3), ("fight", "disc", (700, -440, 12), 104, 3), ("crouch", "disc", (803, -436, 5), 104, 2),
 ("jump_lane", "rect", (711, -447, 6, 3.5), 104, 1.5), ("crouch_lane", "rect", (803, -423, 4, 10), 104, 1.5),
 ("rune_ledge", "disc", (722, -447, 4), 109.5, 1.5), ("arena", "disc", (782, -523, 25), 100, 3),
 ("bridge_s", "disc", (168, 507, 4), 18, 4), ("bridge_n", "disc", (152, 438, 4), 17, 4),
]

# Valley zones: (sdf function -> metres outside, floor function, wall slope k, "core" for erosion masking)
def capsule(pts, r):
    p2 = [(p[0], p[1], 0.0) for p in pts]
    return lambda x, y: poly_dist_z(x, y, p2)[0] - r
def path_floor(pts):
    return lambda x, y: poly_dist_z(x, y, pts)[1]
def disc(cx, cy, r): return lambda x, y: math.hypot(x - cx, y - cy) - r
def rect(cx, cy, hx, hy):
    def f(x, y):
        dx, dy = abs(x - cx) - hx, abs(y - cy) - hy
        return math.hypot(max(dx, 0), max(dy, 0)) + min(max(dx, dy), 0)
    return f
def const(z): return lambda x, y: z
def und(f, amp, scale=140.0, seed=300):
    return lambda x, y: f(x, y) + amp * (fbm(x / scale, y / scale, 3, seed) - 0.5) * 2.0
def poly(pg): return lambda x, y: poly_sdf(x, y, pg)

GORGE_BASE = [(190, 178), (250, 168), (330, 166), (400, 150), (478, 127), (560, 105), (640, 72), (760, 60)]
ZONES = [
 # name, sdf, floor, k
 ("floodplain", capsule(RIVER3, 50), und(lambda x, y: zr(x) + 0.06 * max(0.0, abs(y - river_y(x))), 1.2, 90, 301), 1.0),
 ("gorge_floor", poly(GORGE_BASE + [(880, 70), (880, 110), (560, 270), (330, 425), (200, 455)]),
     und(lambda x, y: zr(x) + 3 + 0.07 * max(0.0, river_y(x) - y), 4.0, 110, 302), 3.0),
 ("south_bank", poly([(-160, 585), (40, 545), (160, 515), (330, 458), (470, 380), (560, 330), (560, 690), (-160, 700)]),
     und(lambda x, y: zr(x) + 4 + 0.17 * max(0.0, y - river_y(x) - 20) + 0.35 * max(0.0, y - river_y(x) - 190), 5.0, 120, 303), 1.25),
 ("fan", poly([(-290, 10), (-70, -5), (140, 10), (162, 140), (120, 260), (70, 345), (-150, 352), (-300, 350)]), und(fan_F, 1.6, 120, 304), 1.15),
 ("terraces", poly([(-300, 345), (55, 345), (40, 440), (-150, 455), (-320, 470)]), fan_F, 1.0),
 ("west_face", poly([(-665, 245), (-520, 252), (-380, 250), (-372, 120), (-370, -40), (-430, -160), (-560, -170), (-665, -150), (-680, 60)]),
     lambda x, y: face_F(x, y) + 5.0 * (fbm(x / 38.0, y / 170.0, 3, 305) - 0.5) * 2.0, 1.1),
 ("forest_valley", poly([(-150, -120), (-20, -112), (90, -120), (150, -210), (170, -300), (140, -470), (0, -490), (-130, -470), (-160, -380), (-150, -300)]),
     und(lambda x, y: 108 + 0.11 * max(0.0, -150 - y) + 0.03 * abs(x - 20), 3.0, 90, 306), 1.15),
 ("warehouse", disc(-222, 62, 30), const(84), 1.0),
 ("fort", disc(-170, -92, 26), const(126), 1.25),
 ("fort_spur", capsule([(-170, -92), (-130, -20)], 14), path_floor([(-170, -92, 126), (-130, -20, 96)]), 1.25),
 ("hut", disc(-380, -120, 30), const(200), 1.1),
 ("descent", capsule([p[:2] for p in PATHS["descent"]], 7), path_floor(PATHS["descent"]), 1.0),
 ("forest_in", capsule([p[:2] for p in PATHS["forest_in"]], 10), path_floor(PATHS["forest_in"]), 1.0),
 ("cliff", capsule([p[:2] for p in PATHS["cliff"]], 2.0), path_floor(PATHS["cliff"]), 2.6),
 ("shrine", disc(560, 50, 20), const(110), 2.6),
 ("gorge", capsule([p[:2] for p in PATHS["gorge"]], 3.0), path_floor(PATHS["gorge"]), 3.6),
 ("clearing", disc(672, -275, 20), const(96), 1.7),
 ("to_gate", capsule([p[:2] for p in PATHS["to_gate"]], 3.5), path_floor(PATHS["to_gate"]), 1.7),
 ("dark_basin", poly([(735, -200), (810, -185), (880, -200), (880, -380), (825, -392), (752, -320)]), und(const(70), 4.0, 70, 307), 1.25),
 ("plaza", rect(752, -412, 48, 18), const(104), 1.7),
 ("fight", disc(700, -440, 12), const(104), 1.7),
 ("crouch", disc(803, -436, 5), const(104), 3.0),
 ("rune_ledge", disc(722, -447, 4), const(109.5), 4.0),
 ("gate_pass", capsule([p[:2] for p in PATHS["gate_pass"]], 3.0), path_floor(PATHS["gate_pass"]), 4.5),
 ("arena", disc(782, -523, 26), const(100), 1.9),
 ("trail_in", capsule([p[:2] for p in PATHS["trail_in"]], 6), path_floor(PATHS["trail_in"]), 1.0),
]
WARPED = {"floodplain", "gorge_floor", "south_bank", "fan", "terraces", "west_face", "forest_valley", "dark_basin", "warehouse", "fort", "fort_spur", "hut", "descent", "forest_in", "trail_in"}
# zones that must stay crisp (no erosion, no detail noise inside)
def zone_bbox_ok(sdf, x, y): return True

def mountains(x, y):
    wx = x + 260 * (fbm(x / 600 + 3, y / 600 + 9, 3, 51) - 0.5)
    wy = y + 260 * (fbm(x / 600 + 13, y / 600 + 1, 3, 52) - 0.5)
    r = ridged(wx / 640.0, wy / 640.0, 5, 61, 2.4)
    r2 = ridged(wx / 210.0 + 7, wy / 210.0 + 3, 4, 71, 2.0)
    rim = max(abs(x), abs(y))
    base = 150 + 640 * (r ** 1.3) + 55 * r2 + 380 * ss(650, 1000, rim)
    # a few dominant summits for the skyline inside the landscape
    for cx, cy, hgt, rad in [(-700, -620, 330, 260), (300, -760, 260, 220), (900, -700, 240, 260), (-900, 300, 220, 260), (700, 820, 260, 260), (-600, 860, 240, 260)]:
        base += hgt * math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (rad * rad))
    return sightcap(x, y, base)
O_V = (-80.0, 160.0, 64.0)
SIGHT = [((700.0, 8600.0), 12.0), ((-1900.0, -5300.0), 10.0)]
def sightcap(x, y, z, ang=math.radians(14.0)):
    for T, half in SIGHT:
        a = math.atan2(T[1] - O_V[1], T[0] - O_V[0]); b = math.atan2(y - O_V[1], x - O_V[0])
        da = abs(math.atan2(math.sin(a - b), math.cos(a - b)))
        w = 1.0 - ss(math.radians(half * 0.55), math.radians(half), da)
        dd = math.hypot(x - O_V[0], y - O_V[1])
        if w > 0 and dd > 420:
            cap = O_V[2] + math.tan(ang) * dd + 25.0 * (fbm(x / 60.0, y / 60.0, 3, 501) - 0.5)
            if z > cap: z = z + (cap - z) * w
    return z

# ---------------------------------------------------------------- macro grid
log("macro grid", NM, "x", NM)
macro = array.array("f", [0.0]) * (NM * NM)
core = array.array("f", [0.0]) * (NM * NM)        # min zone sdf (m), <0 inside a zone
for j in range(NM):
    y = -HALF + j * MSTEP
    for i in range(NM):
        x = -HALF + i * MSTEP
        # domain warp for the wall edges only
        wxo = 44.0 * (fbm(x / 170.0, y / 170.0, 3, 7) - 0.5) + 12.0 * (fbm(x / 45.0, y / 45.0, 2, 17) - 0.5)
        wyo = 44.0 * (fbm(x / 170.0 + 50, y / 170.0 + 50, 3, 8) - 0.5) + 12.0 * (fbm(x / 45.0 + 9, y / 45.0 + 9, 2, 18) - 0.5)
        best = 1e9; mind = 1e9
        kn = 0.7 + 0.6 * fbm(x / 110.0, y / 110.0, 3, 11)
        for name, sdf, flo, k in ZONES:
            d = sdf(x, y)
            if d < mind: mind = d
            if d > 0:
                # crisp story spaces keep a clean edge; the big zones get an irregular one
                dw = max(0.0, sdf(x + wxo, y + wyo)) if name in WARPED else d
                kk = k * kn if name in WARPED else k
                v = flo(x, y) + kk * dw * (0.55 + 0.75 * ss(0.0, 70.0, dw))
            else:
                v = flo(x, y)
            if v - best < 40:
                best = smin(best, v, 6.0) if best < 1e8 else v
        m = mountains(x, y)
        macro[j * NM + i] = smin(best, m, 25.0)
        core[j * NM + i] = mind
    if j % 50 == 0: log("row", j)

def at(a, i, j): return a[j * NM + i]

# ---------------------------------------------------------------- thermal + hydraulic erosion (mountains only)
emask = array.array("f", [ss(6.0, 40.0, c) for c in core])        # 0 at zone cores, 1 on the mountains
log("thermal")
TAL = MSTEP * math.tan(math.radians(42))
for it in range(12):
    for j in range(1, NM - 1):
        for i in range(1, NM - 1):
            k0 = j * NM + i
            if emask[k0] < 0.5: continue
            h = macro[k0]
            for kn in (k0 + 1, k0 - 1, k0 + NM, k0 - NM):
                d = h - macro[kn]
                if d > TAL * 1.6:     # only really steep spots shed material (keeps cliffs, makes scree at bases)
                    mv = (d - TAL * 1.6) * 0.12 * emask[k0] * emask[kn]
                    macro[k0] -= mv; macro[kn] += mv; h -= mv
log("hydraulic")
pre = array.array("f", macro)
rnd = random.Random(7)
def grad(px, py):
    i, j = int(px), int(py)
    fx, fy = px - i, py - j
    a = macro[j * NM + i]; b = macro[j * NM + i + 1]; c = macro[(j + 1) * NM + i]; d = macro[(j + 1) * NM + i + 1]
    gx = (b - a) * (1 - fy) + (d - c) * fy
    gy = (c - a) * (1 - fx) + (d - b) * fx
    h = a * (1 - fx) * (1 - fy) + b * fx * (1 - fy) + c * (1 - fx) * fy + d * fx * fy
    return gx, gy, h
def deposit(px, py, amt):
    i, j = int(px), int(py); fx, fy = px - i, py - j
    for di, dj, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        kk = (j + dj) * NM + i + di
        macro[kk] += amt * w * (emask[kk] if amt < 0 else 1.0)
NDROP = 120000
for n in range(NDROP):
    px, py = rnd.uniform(1, NM - 2), rnd.uniform(1, NM - 2)
    if emask[int(py) * NM + int(px)] < 0.3: continue
    dx = dy = 0.0; sp = 1.0; water = 1.0; sed = 0.0
    for life in range(45):
        gx, gy, h = grad(px, py)
        dx = dx * 0.08 - gx * 0.92; dy = dy * 0.08 - gy * 0.92
        L = math.hypot(dx, dy)
        if L < 1e-6: break
        dx /= L; dy /= L
        nx, ny = px + dx, py + dy
        if nx < 1 or ny < 1 or nx >= NM - 2 or ny >= NM - 2: break
        _, _, nh = grad(nx, ny)
        dh = nh - h
        cap = max(-dh * sp * water * 4.0, 0.02)
        if sed > cap or dh > 0:
            amt = min(dh, sed) if dh > 0 else (sed - cap) * 0.3
            sed -= amt; deposit(px, py, amt)
        else:
            amt = min((cap - sed) * 0.3, -dh)
            deposit(px, py, -amt); sed += amt
        sp = math.sqrt(max(0.0, sp * sp + dh * -0.35))
        water *= 0.985
        px, py = nx, ny
    if n % 40000 == 0: log("drops", n)

log("blur erosion delta")
delta = array.array("f", [macro[k] - pre[k] for k in range(NM * NM)])
for it in range(2):
    nd = array.array("f", delta)
    for j in range(1, NM - 1):
        for i in range(1, NM - 1):
            k = j * NM + i
            nd[k] = (delta[k] * 4 + delta[k - 1] + delta[k + 1] + delta[k - NM] + delta[k + NM]) / 8.0
    delta = nd
for k in range(NM * NM): macro[k] = pre[k] + delta[k] * 1.4
# ---------------------------------------------------------------- full resolution
log("upsample + detail")
H = array.array("f", [0.0]) * (N * N)
for J in range(N):
    y = -HALF + J
    fj = J / MSTEP; j0 = min(int(fj), NM - 2); ty = fj - j0
    for I in range(N):
        fi = I / MSTEP; i0 = min(int(fi), NM - 2); tx = fi - i0
        k = j0 * NM + i0
        a, b, c, d = macro[k], macro[k + 1], macro[k + NM], macro[k + NM + 1]
        h = (a * (1 - tx) + b * tx) * (1 - ty) + (c * (1 - tx) + d * tx) * ty
        em = (emask[k] * (1 - tx) + emask[k + 1] * tx) * (1 - ty) + (emask[k + NM] * (1 - tx) + emask[k + NM + 1] * tx) * ty
        if em > 0.02:
            x = -HALF + I
            sl = min(1.5, math.hypot(b - a, c - a) / MSTEP)
            h += em * (0.2 + 0.7 * sl) * (1.0 * (ridged(x / 40.0, y / 40.0, 2, 91, 1.6) - 0.45) + 0.25 * (vnoise(x / 11.0, y / 11.0, 95) - 0.5))
        H[J * N + I] = h
    if J % 200 == 0: log("row", J)

def idx(x, y): return int(round(y + HALF)) * N + int(round(x + HALF))
def hval(x, y):
    fx, fy = x + HALF, y + HALF
    i, j = int(fx), int(fy); tx, ty = fx - i, fy - j
    k = j * N + i
    return (H[k] * (1 - tx) + H[k + 1] * tx) * (1 - ty) + (H[k + N] * (1 - tx) + H[k + N + 1] * tx) * ty

# terraces (stepped fields with risers along the contours)
log("terraces")
TER = [(-300, 345), (55, 345), (40, 440), (-320, 470)]
STEP = 2.4
for J in range(int(330 + HALF), int(485 + HALF)):
    y = J - HALF
    for I in range(int(-335 + HALF), int(70 + HALF)):
        x = I - HALF
        d = poly_sdf(x, y, TER)
        if d > 0: continue
        w = ss(0.0, 10.0, -d)
        k = J * N + I
        h = H[k]
        q = h / STEP; f = q - math.floor(q)
        ht = (math.floor(q) + ss(0.8, 1.0, f)) * STEP
        H[k] = lerp(h, ht, w)

# platforms
log("platforms")
for name, kind, prm, z, sh in PLAT:
    if kind == "disc":
        cx, cy, r = prm; ext = r + sh
        sdf = lambda x, y: math.hypot(x - cx, y - cy) - r
    else:
        cx, cy, hx, hy = prm; ext = max(hx, hy) + sh
        sdf = rect(cx, cy, hx, hy)
    for J in range(int(cy - ext + HALF), int(cy + ext + HALF) + 1):
        for I in range(int(cx - ext + HALF), int(cx + ext + HALF) + 1):
            x, y = I - HALF, J - HALF
            d = sdf(x, y)
            if d > sh: continue
            k = J * N + I
            H[k] = lerp(z, H[k], ss(0.0, sh, d))

# paths
log("paths")
for name, pts in PATHS.items():
    w, sh = PW[name]
    hw = w / 2.0
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    for J in range(int(min(ys) - hw - sh - 2 + HALF), int(max(ys) + hw + sh + 2 + HALF) + 1):
        for I in range(int(min(xs) - hw - sh - 2 + HALF), int(max(xs) + hw + sh + 2 + HALF) + 1):
            x, y = I - HALF, J - HALF
            d, z = poly_dist_z(x, y, pts)
            if d > hw + sh: continue
            k = J * N + I
            t = ss(hw, hw + sh, d)
            H[k] = lerp(z, H[k], t)

# river channel (cut last)
log("river")
for J in range(N):
    y = J - HALF
    for I in range(0, N, 1):
        pass
xs = [p[0] for p in RIVER]
for J in range(N):
    y = J - HALF
    # only rows near the river
    if y < 0 or y > 700: continue
    for I in range(N):
        x = I - HALF
        ry = river_y(x)
        if abs(y - ry) > 60: continue
        d, _ = poly_dist_z(x, y, RIVER3)
        if d > 34: continue
        z0 = zr(x)
        bed = z0 - 2.8 + 3.6 * ss(4.0, 17.0, d) + 1.2 * ss(17.0, 34.0, d)
        k = J * N + I
        if d < 17: H[k] = min(H[k], bed) if d > 12 else bed
        else: H[k] = min(H[k], lerp(bed, H[k], ss(17.0, 34.0, d)))

# ---------------------------------------------------------------- encode + stats
log("encode")
mn, mx = min(H), max(H)
log("height range", round(mn, 1), round(mx, 1))
raw = bytearray()
for J in range(N):
    raw.append(0)
    row = bytearray(4 * N)
    for I in range(N):
        v = int(round(32768 + H[J * N + I] * 32.0))
        v = 0 if v < 0 else (65535 if v > 65535 else v)
        o = 4 * I
        row[o] = v >> 8; row[o + 1] = v & 255; row[o + 2] = 0; row[o + 3] = 255
    raw += row
def png(path, w, h, data, ctype, bitdepth=8):
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, bitdepth, ctype, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(bytes(data), 6)))
        f.write(chunk(b"IEND", b""))
png(OUT, N, N, raw, 6)
log("wrote", OUT)

# preview: hillshade + elevation tint + paths, 1009 px
P = 1009; S = 2
pr = bytearray()
for j in range(P):
    pr.append(0)
    for i in range(P):
        I, J = min(i * S, N - 2), min(j * S, N - 2)
        h = H[J * N + I]
        gx = H[J * N + I + 1] - H[J * N + I]; gy = H[(J + 1) * N + I] - H[J * N + I]
        nl = (-gx * 0.6 + -gy * 0.6 + 1.0) / math.sqrt(gx * gx + gy * gy + 1.0)
        sh = max(0.0, min(1.0, 0.45 + 0.55 * nl))
        t = max(0.0, min(1.0, h / 500.0))
        if h < zr(I - HALF) + 0.3: col = (70, 110, 150)
        else: col = (int(120 + 110 * t), int(110 + 100 * t), int(80 + 150 * t))
        pr += bytes((int(col[0] * sh), int(col[1] * sh), int(col[2] * sh)))
img = bytearray(pr)
def mark(x, y, c, r=1):
    i0, j0 = int((x + HALF) / S), int((y + HALF) / S)
    for dj in range(-r, r + 1):
        for di in range(-r, r + 1):
            i, j = i0 + di, j0 + dj
            if 0 <= i < P and 0 <= j < P:
                o = j * (1 + 3 * P) + 1 + 3 * i
                img[o:o + 3] = bytes(c)
for name, pts in PATHS.items():
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L / 2) + 1
        for s in range(n + 1):
            t = s / n; mark(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (230, 40, 40), 0)
png(PREV, P, P, img, 2)

# validation: path grades and heights at key points
rep = {}
for name, pts in PATHS.items():
    mxg = 0.0; worst = None
    L = plen(pts); n = int(L / 2)
    prev = None
    for a, b in zip(pts, pts[1:]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1]); m = max(1, int(seg / 2))
        for s in range(m + 1):
            t = s / m; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            h = hval(x, y)
            if prev:
                dd = math.hypot(x - prev[0], y - prev[1])
                if dd > 0.5:
                    g = abs(h - prev[2]) / dd
                    if g > mxg: mxg, worst = g, (round(x), round(y))
            prev = (x, y, h)
    rep[name] = (round(L), round(math.degrees(math.atan(mxg)), 1), worst)
    log("path %-10s len %5.0f m  max slope %5.1f deg at %s" % (name, L, math.degrees(math.atan(mxg)), worst))
json.dump({"paths": rep, "range": [mn, mx]}, open(OUT + ".json", "w"))
log("done")

# Backdrop mountain ring around L_HunzaValley as an OBJ (metres, Z up). Hero Rakaposhi-style massif to the SOUTH (+Y),
# Ladyfinger-style needle to the NNW, low notch to the EAST (+X) for sunrise. Inner part stays under the landscape rim.
import math, sys
RI, RO = 1050.0, 28000.0
NR, NT = 300, 1440
def h2(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 2147483647) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
def vnoise(x, y, seed):
    ix, iy = math.floor(x), math.floor(y); fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = h2(ix, iy, seed), h2(ix + 1, iy, seed); c, d = h2(ix, iy + 1, seed), h2(ix + 1, iy + 1, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy
def ridged(x, y, octaves, seed, p=2.2):
    total, amp, freq, weight, norm = 0.0, 1.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        n = 1.0 - abs(vnoise(x * freq, y * freq, seed + o) * 2.0 - 1.0)
        n = (n ** p) * weight; weight = min(1.0, max(0.0, n * 2.0))
        total += n * amp; norm += amp; amp *= 0.5; freq *= 2.03
    return total / norm
def fbm(x, y, octaves, seed):
    t, a, f, nrm = 0.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        t += vnoise(x * f, y * f, seed + o) * a; nrm += a; a *= 0.5; f *= 2.1
    return t / nrm
def ss(e0, e1, x):
    t = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
def angdiff(a, b): return abs(math.atan2(math.sin(a - b), math.cos(a - b)))
O = (-80.0, 160.0, 64.0)                   # village square (sightline origin)
def sightcap(x, y, z, ang=math.radians(14.0)):
    for T, half in ((RAKA, 11.0), (LADY, 9.0)):
        a = math.atan2(T[1] - O[1], T[0] - O[0]); b = math.atan2(y - O[1], x - O[0])
        w = 1.0 - ss(math.radians(half * 0.6), math.radians(half), angdiff(a, b))
        dd = math.hypot(x - O[0], y - O[1])
        if w > 0 and dd > 500:
            ridges = ridged(x / 700.0, y / 700.0, 5, 88, 1.8)
            cap = O[2] + math.tan(math.radians(4.0)) * dd + (0.06 * dd + 60.0) * ridges
            if z > cap: z = z + (cap - z) * w
    return z
def gapw(x, y):
    b = math.atan2(y - O[1], x - O[0]); w = 0.0
    for T, half in ((RAKA, 11.0), (LADY, 9.0)):
        a = math.atan2(T[1] - O[1], T[0] - O[0]); w = max(w, 1.0 - ss(math.radians(half * 0.6), math.radians(half), angdiff(a, b)))
    return w
# hero features: (x, y, height, radius, sharpness)
RAKA = (700.0, 8600.0)                     # south
LADY = (-1900.0, -5300.0)                  # NNW, ~5.6 km
verts = []
for j in range(NT):
    th = 2 * math.pi * j / NT
    east = 1.0 - ss(math.radians(18), math.radians(45), angdiff(th, 0.0))       # 1 in the east notch
    var = 0.7 + 0.6 * fbm(math.cos(th) * 2.5 + 10, math.sin(th) * 2.5 + 10, 3, 5)
    for i in range(NR):
        u = i / (NR - 1.0)
        r = RI + (RO - RI) * (u ** 1.8)
        x, y = r * math.cos(th), r * math.sin(th)
        rise = ss(1350.0, 4200.0 + 3000 * east, r)
        wx = x + 1500 * (fbm(x / 4000 + 31, y / 4000 + 7, 3, 9) - 0.5); wy = y + 1500 * (fbm(x / 4000 + 3, y / 4000 + 57, 3, 10) - 0.5)
        n = ridged(wx / 3600.0, wy / 3600.0, 7, 17)
        rd = ridged(wx / 700.0, wy / 700.0, 4, 41)
        far = 1.0 - 0.35 * ss(15000.0, RO, r)
        z = 380.0 + (3300.0 * (1 - 0.65 * east) * var * far * (0.12 + 0.88 * n ** 1.3) + (rd - 0.35) * 260.0) * rise
        z = sightcap(x, y, z)
        # Rakaposhi-style massif: broad pyramid with a sharp summit ridge
        d = math.hypot(x - RAKA[0], (y - RAKA[1]) * 0.8)
        z = max(z, 380.0 + 6200.0 * math.exp(-(d / 2900.0) ** 1.35) * (0.86 + 0.14 * ridged(wx / 900, wy / 900, 3, 77)) * (1.0 - ss(3600.0, 6200.0, d)))
        # Ladyfinger-style needle on a jagged ridge
        dn = math.hypot(x - LADY[0], y - LADY[1])
        z = max(z, 380.0 + 700.0 * math.exp(-(dn / 900.0) ** 1.4))
        if r < 1500.0:                           # stay hidden under the landscape rim
            z = min(z, 110.0 if r < 1150.0 else 110.0 + (r - 1150.0) * 1.3)
        # the river valley continues out of the map (west and east)
        if x < -900.0:
            dv = abs(y - (625.0 + (x + 1000.0) * 0.12)); z = min(z, -4.0 + 0.55 * max(0.0, dv - 45.0) + 0.02 * (-x))
        elif x > 900.0:
            dv = abs(y - (50.0 - (x - 1000.0) * 0.15)); z = min(z, 20.0 + 0.55 * max(0.0, dv - 45.0) + 0.02 * x)
        verts.append((x, y, z))
out = sys.argv[1]
with open(out, "w") as f:
    f.write("# L_HunzaValley backdrop ring, metres\n")
    for (x, y, z) in verts: f.write("v %.1f %.1f %.1f\n" % (x, y, z))
    for (x, y, z) in verts: f.write("vt %.5f %.5f\n" % (x / 2000.0, y / 2000.0))
    for j in range(NT):
        j2 = (j + 1) % NT
        for i in range(NR - 1):
            a = j * NR + i + 1; b = j * NR + i + 2; c = j2 * NR + i + 1; d = j2 * NR + i + 2
            f.write("f %d/%d %d/%d %d/%d\n" % (a, a, b, b, c, c))
            f.write("f %d/%d %d/%d %d/%d\n" % (b, b, d, d, c, c))
zs = [v[2] for v in verts]
print("verts", len(verts), "z", round(min(zs)), round(max(zs)))
import json
print("raka top", max(v[2] for v in verts if math.hypot(v[0]-RAKA[0], v[1]-RAKA[1]) < 1500), "lady top", max(v[2] for v in verts if math.hypot(v[0]-LADY[0], v[1]-LADY[1]) < 400))

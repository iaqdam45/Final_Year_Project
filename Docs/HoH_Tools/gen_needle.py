# Ladyfinger-style rock needle as its own mesh (metres, local origin at its base centre, Z up).
import math, sys
NR, NT = 140, 360
R0 = 1300.0
def h2(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 2147483647) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
def vnoise(x, y, seed):
    ix, iy = math.floor(x), math.floor(y); fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = h2(ix, iy, seed), h2(ix + 1, iy, seed); c, d = h2(ix, iy + 1, seed), h2(ix + 1, iy + 1, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy
def ridged(x, y, octaves, seed, p=2.0):
    total, amp, freq, weight, norm = 0.0, 1.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        n = 1.0 - abs(vnoise(x * freq, y * freq, seed + o) * 2.0 - 1.0)
        n = (n ** p) * weight; weight = min(1.0, max(0.0, n * 2.0))
        total += n * amp; norm += amp; amp *= 0.5; freq *= 2.03
    return total / norm
verts = []
for j in range(NT):
    th = 2 * math.pi * j / NT
    # irregular cross-section: flutes + a lean
    rad_mod = 1.0 + 0.35 * (ridged(math.cos(th) * 3 + 5, math.sin(th) * 3 + 5, 4, 3) - 0.5) + 0.15 * math.cos(th - 0.8)
    for i in range(NR):
        u = i / (NR - 1.0)
        r = R0 * (u ** 1.6)
        x, y = r * math.cos(th), r * math.sin(th)
        rr = r / rad_mod
        spire = 3000.0 * math.exp(-(rr / 140.0) ** 1.5)
        shoulder = 1150.0 * math.exp(-(rr / 520.0) ** 1.3) * (0.75 + 0.5 * ridged(x / 260.0, y / 260.0, 4, 21))
        crag = 90.0 * (ridged(x / 60.0, y / 60.0, 3, 31) - 0.4) * min(1.0, (spire + shoulder) / 800.0)
        z = max(spire, shoulder) + crag
        if i == NR - 1: z = -150.0
        verts.append((x, y, z))
with open(sys.argv[1], "w") as f:
    for v in verts: f.write("v %.2f %.2f %.2f\n" % v)
    for v in verts: f.write("vt %.5f %.5f\n" % (v[0] / 300.0, v[2] / 300.0))
    f.write("v 0 0 %.2f\nvt 0 0\n" % (verts[0][2] + 20))
    top = len(verts) + 1
    for j in range(NT):
        j2 = (j + 1) % NT
        for i in range(NR - 1):
            a = j * NR + i + 1; b = j * NR + i + 2; c = j2 * NR + i + 1; d = j2 * NR + i + 2
            f.write("f %d/%d %d/%d %d/%d\n" % (a, a, b, b, c, c)); f.write("f %d/%d %d/%d %d/%d\n" % (b, b, d, d, c, c))
print("needle verts", len(verts), "top", max(v[2] for v in verts))

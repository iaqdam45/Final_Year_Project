# Skirt between the landscape's square edge (+-1008 m) and the backdrop ring (starts at r 1050): closes the sky gap in the east notch.
import math, sys, array
S, T = sys.argv[1], sys.argv[2]
src = open(T + "/gen_backdrop.py").read(); ns = {}
exec(src[:src.index("verts = []")], ns)
ss, fbm, ridged, angdiff, sightcap, RAKA, LADY = (ns[k] for k in ("ss", "fbm", "ridged", "angdiff", "sightcap", "RAKA", "LADY"))
RI, RO = ns["RI"], ns["RO"]
def zring(x, y):
    th = math.atan2(y, x); r = math.hypot(x, y)
    east = 1.0 - ss(math.radians(18), math.radians(45), angdiff(th, 0.0))
    var = 0.7 + 0.6*fbm(math.cos(th)*2.5 + 10, math.sin(th)*2.5 + 10, 3, 5)
    rise = ss(1350.0, 4200.0 + 3000*east, r)
    wx = x + 1500*(fbm(x/4000 + 31, y/4000 + 7, 3, 9) - 0.5); wy = y + 1500*(fbm(x/4000 + 3, y/4000 + 57, 3, 10) - 0.5)
    n = ridged(wx/3600.0, wy/3600.0, 7, 17); rd = ridged(wx/700.0, wy/700.0, 4, 41); far = 1.0 - 0.35*ss(15000.0, RO, r)
    z = 380.0 + (3300.0*(1 - 0.65*east)*var*far*(0.12 + 0.88*n**1.3) + (rd - 0.35)*260.0)*rise
    z = sightcap(x, y, z)
    if r < 1500.0: z = min(z, 110.0 if r < 1150.0 else 110.0 + (r - 1150.0)*1.3)
    if x < -900.0:
        dv = abs(y - (625.0 + (x + 1000.0)*0.12)); z = min(z, -4.0 + 0.55*max(0.0, dv - 45.0) + 0.02*(-x))
    elif x > 900.0:
        dv = abs(y - (50.0 - (x - 1000.0)*0.15)); z = min(z, 20.0 + 0.55*max(0.0, dv - 45.0) + 0.02*x)
    return z
HM = array.array("H"); HM.frombytes(open(S + "/p6/cache_hm.bin", "rb").read()); HW = 2017
def hl(x, y): i, j = min(HW-1, max(0, int(round(x + 1008)))), min(HW-1, max(0, int(round(y + 1008)))); return HM[j*HW + i]/32.0 - 1024.0
# border walk, counter-clockwise in (x, y): east edge going +y, south going -x, west going -y, north going +x
E = 1008.0; st = 4.0; B = []
for k in range(int(2*E/st)): B.append((E, -E + k*st))
for k in range(int(2*E/st)): B.append((E - k*st, E))
for k in range(int(2*E/st)): B.append((-E, E - k*st))
for k in range(int(2*E/st)): B.append((-E + k*st, -E))
TS = [0.0, 0.1, 0.25, 0.45, 0.7, 1.0]
verts = []
for bx, by in B:
    rb = math.hypot(bx, by); ux, uy = bx/rb, by/rb; ro = max(rb, RI) + 70.0; ze = hl(bx, by) - 0.4
    x1, y1 = ux*ro, uy*ro; z1 = zring(x1, y1)
    for t in TS:
        x, y = bx + (x1 - bx)*t, by + (y1 - by)*t
        s = t*t*(3 - 2*t); z = ze + (z1 - ze)*s + (math.sin(x*0.07) + math.cos(y*0.05))*6.0*t*(1 - t)
        verts.append((x, y, z))
NR, NT = len(TS), len(B)
with open(S + "/p6/SM_HV_BackdropSkirt.obj", "w") as f:
    f.write("# landscape-edge skirt, metres\n")
    for v in verts: f.write("v %.2f %.2f %.2f\n" % v)
    for v in verts: f.write("vt %.5f %.5f\n" % (v[0]/2000.0, v[1]/2000.0))
    for j in range(NT):
        j2 = (j + 1) % NT
        for i in range(NR - 1):
            a = j*NR + i + 1; b = j*NR + i + 2; c = j2*NR + i + 1; d = j2*NR + i + 2
            f.write("f %d/%d %d/%d %d/%d\n" % (a, a, b, b, c, c)); f.write("f %d/%d %d/%d %d/%d\n" % (b, b, d, d, c, c))
gap = [(bx, by, round(hl(bx, by)), round(zring(*(lambda r: (bx/r*1060, by/r*1060))(math.hypot(bx, by))))) for bx, by in B[::60]]
print(len(verts), "verts; sample edge vs ring z:", gap[:12])

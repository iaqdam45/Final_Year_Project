import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS
hv.clear("Arena_"); hv.clear("BO_ArenaPillar")
R = random.Random(33)
CX, CY = 782.0, -523.0; GZ = hv.ground(CX, CY); AD = "Env/Arena"
ASH = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_"
SD, SG = ASH + "StoneDark_Ash", ASH + "StoneGrey_Ash"
BLK = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Rock_Black_"; RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"
DW = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_DeadWood"
A = kit.Frame(CX, CY, GZ, 0, AD + "/Ruins", "Arena_R")
def P(r, a): return r*math.cos(math.radians(a)), r*math.sin(math.radians(a))
ENTRY, ARCH = 107.0, 287.0
def near(a, b, w): return abs((a - b + 180) % 360 - 180) < w
# ---- pillars
pil = []
for a in range(0, 360, 30):
    if near(a, ENTRY, 18) or near(a, ARCH, 18): continue
    x, y = P(22.5, a); intact = a in (0, 180, 210)
    h = 10.0 if intact else R.uniform(2.0, 7.5)
    A.box(x, y, -0.5, 0.6, 2.4, 2.4, SD, yaw=a); A.box(x, y, 0.6, 0.8, 2.0, 2.0, SG, yaw=a, col=False)
    A.cyl(x, y, 0.8, 0.8 + h, 1.6, SG)
    for k in range(int(h/1.6)): A.cyl(x, y, 0.8 + (k+1)*1.6 - 0.08, 0.8 + (k+1)*1.6, 1.72, SD, col=False)
    if intact: A.box(x, y, 0.8 + h, 1.4 + h, 2.5, 2.5, SD, yaw=a); A.box(x, y, 1.4 + h, 1.6 + h, 2.8, 2.8, SG, yaw=a, col=False)
    else:
        A.box(x, y, 0.8 + h - 0.1, 0.8 + h + 0.5, 1.4, 1.1, SG, yaw=R.uniform(0, 90), pitch=R.uniform(10, 25), roll=R.uniform(-20, 20), col=False)
        for k in range(R.randint(1, 3)):                                  # toppled drums, lying toward the rim
            d = 2.0 + k*1.7; ox, oy = P(22.5 + R.uniform(-0.5, 1.5), a + R.uniform(-6, 6) + (d*2 if k else 0))
            c = A.cyl(ox, oy, 0.55, 0.55 + 1.5, 1.6, SG)
            c.set_actor_rotation(unreal.Rotator(roll=0, pitch=90, yaw=a + R.uniform(-40, 40)), False)
            c.set_actor_location(c.get_actor_location() - unreal.Vector(0, 0, 0.3*100), False, False)
    pil.append(a)
# ---- broken ring wall between pillars
W = kit.Frame(CX, CY, GZ, 0, AD + "/Walls", "Arena_W")
for k in range(72):
    a = k*5 + 2.5
    if near(a, ENTRY, 16) or near(a, ARCH, 14) or any(near(a, p, 3.5) for p in pil): continue
    if R.random() < 0.25: continue
    x, y = P(24.3, a); h = R.uniform(0.5, 3.2)
    W.box(x, y, -0.6, h, 2.3, 1.0, R.choice([SD, SD, SG]), yaw=a + 90 + R.uniform(-3, 3))
# ---- floor: concentric worn flagstones + central carved circle (no collision, flush)
Fl = kit.Frame(CX, CY, GZ, 0, AD + "/Floor", "Arena_F")
nf = 0
for ring in range(2, 10):
    r = ring*2.2; n = int(2*math.pi*r/2.0)
    for k in range(n):
        if R.random() < 0.18: continue
        a = k*360.0/n + ring*7; x, y = P(r, a)
        Fl.box(x, y, -0.06, R.uniform(0.0, 0.03), 2.0, 2.0, R.choice([SG, SG, SD]), yaw=a + R.uniform(-3, 3), col=False); nf += 1
for k in range(24):
    a = k*15; x, y = P(3.0, a); Fl.box(x, y, -0.02, 0.06, 0.9, 0.35, SD, yaw=a + 90, col=False)
Fl.cyl(0, 0, -0.05, 0.04, 3.4, SD, col=False)
for k in range(8): x, y = P(1.1, k*45); Fl.box(x, y, 0.03, 0.07, 0.15, 0.8, SG, yaw=k*45, col=False)
# ---- backdrop: colossal ruined archway against the far cliff
ax, ay = P(23.0, ARCH); Ar = kit.Frame(CX + ax, CY + ay, GZ, ARCH, AD + "/Archway", "Arena_Arch")   # local x = outward, y = tangential
for s in (-1, 1):
    Ar.box(0, s*7.5, -1.0, 22.0, 3.6, 3.6, SD); Ar.box(0, s*7.5, 22.0, 23.0, 4.2, 4.2, SG)
    for z in (1.0, 6.0, 11.0, 16.0): Ar.box(-1.85, s*7.5, z, z + 0.3, 0.16, 3.8, SG, col=False)
Ar.box(0, -3.5, 23.0, 26.5, 3.8, 11.5, SD)                              # half-lintel still standing on the left pillar
Ar.box(-0.2, -3.5, 26.5, 27.1, 4.2, 12.0, SG, col=False)
fl = Ar.box(-5.5, 3.8, 0.0, 3.4, 3.6, 8.0, SD, pitch=0, roll=18, yaw=25)         # the fallen right half, cracked in the dust
Ar.box(-4.0, 7.0, 0.0, 1.2, 2.0, 2.4, SG, yaw=40, roll=-12, col=False)
for k in range(14):
    y = R.uniform(-12, 12); x = R.uniform(0.5, 4); n = R.choice(["yickafjr", "yh4ncfz", "yidvbd0"]); sc = R.uniform(1.2, 3.0)
    wx, wy = Ar.w(x, y); hv.spawn(RK + n, "Arena_ArchClad%02d" % k, AD + "/Archway", wx, wy, GZ - 0.6*sc + R.uniform(0, 6), yaw=R.uniform(0, 360),
                                pitch=R.uniform(-20, 20), roll=R.uniform(-20, 20), scale=(sc, sc, sc), mats=[BLK + n], collide=False)
# giant dead tree beside the arch
tx, ty = P(22.0, 248.0)
hv.spawn("/Game/assets/trees/tree2/barrenTree", "Arena_GiantDeadTree", AD + "/Backdrop", CX + tx, CY + ty, GZ - 0.6, yaw=200, roll=4, scale=(0.3, 0.3, 0.36), mats=[DW])
for k in range(4):
    a = 248 + R.uniform(-25, 25); rx, ry = P(22.0 + R.uniform(-2.5, 1.5), a)
    hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Arena_TreeRoot%d" % k, AD + "/Backdrop", CX + rx, CY + ry, GZ + 0.1, yaw=a + R.uniform(-30, 30),
             pitch=R.uniform(-10, 10), scale=(0.9, 0.7, 0.7), mats=[DW], collide=False)
# ---- rim boulders + rubble (r > 19 only)
for k in range(40):
    a = R.uniform(0, 360)
    if near(a, ENTRY, 14): continue
    r = R.uniform(19.5, 25.5); x, y = P(r, a); n = R.choice(["yickafjr", "yh4ncfz", "yidvbd0"])
    sc = R.uniform(0.2, 0.5) if r < 22 else R.uniform(0.6, 1.8)
    hv.spawn(RK + n, "Arena_Rock%02d" % k, AD + "/Rocks", CX + x, CY + y, GZ - 0.3*sc, yaw=R.uniform(0, 360), pitch=R.uniform(-20, 20), roll=R.uniform(-20, 20),
             scale=(sc, sc, sc), mats=[BLK + n], collide=r > 22)
for a in EAS.get_all_level_actors():
    if a.get_actor_label() == "LOC_BossArena": a.set_actor_location(unreal.Vector(CX*100, CY*100, (GZ + 0.1)*100), False, False)
print("pillars", len(pil), "flagstones", nf, "saved", hv.save())

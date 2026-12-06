# Builds blockout.json: grey blockout boxes + LOC markers for L_HunzaValley (metres, +X east, +Y south)
import math, json, random
src = open("gen_valley.py").read().split("\n")
exec("\n".join(src[103:141]))          # PATHS, PW, PLAT
random.seed(7)
def segd(px, py, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / L))
    return math.hypot(px - a[0] - t * dx, py - a[1] - t * dy)
def pathd(px, py, name):
    p = PATHS[name]; return min(segd(px, py, p[i], p[i + 1]) for i in range(len(p) - 1))
def yaw_of(a, b): return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
items = []; groups = {}
def box(label, folder, x, y, sx, sy, sz, yaw=0.0, group=None, zrel=0.0, absz=None, pitch=0.0):
    items.append(dict(label=label, folder=folder, x=x, y=y, sx=sx, sy=sy, sz=sz, yaw=yaw, pitch=pitch, group=group or label, zrel=zrel, absz=absz))
def group(name, x, y, rx, ry, yaw=0.0): groups[name] = dict(x=x, y=y, rx=rx, ry=ry, yaw=yaw)
def local(cx, cy, yaw, lx, ly):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return cx + lx * c - ly * s, cy + lx * s + ly * c
def hollow(name, folder, cx, cy, W, D, H, yaw, door_side="+x", door_w=2.4, door_h=3.0, t=0.5, roof=True):
    """W along local x, D along local y. Walls t thick, door gap in one wall."""
    group(name, cx, cy, W / 2, D / 2, yaw)
    walls = {"+x": (W / 2 - t / 2, 0, t, D), "-x": (-W / 2 + t / 2, 0, t, D), "+y": (0, D / 2 - t / 2, W, t), "-y": (0, -D / 2 + t / 2, W, t)}
    for side, (lx, ly, sx, sy) in walls.items():
        if side == door_side:
            along_x = sx > sy; L = sx if along_x else sy; seg = (L - door_w) / 2
            for k, sgn in ((1, -1), (2, 1)):
                off = sgn * (door_w / 2 + seg / 2)
                px, py = (lx + off, ly) if along_x else (lx, ly + off)
                wx, wy = local(cx, cy, yaw, px, py)
                box("%s_Wall%s_%d" % (name, side.replace("+", "P").replace("-", "N"), k), folder, wx, wy, seg if along_x else sx, sy if along_x else seg, H, yaw, name)
            wx, wy = local(cx, cy, yaw, lx, ly)
            box("%s_Wall%s_Lintel" % (name, side.replace("+", "P").replace("-", "N")), folder, wx, wy, door_w if along_x else sx, sy if along_x else door_w, H - door_h, yaw, name, zrel=door_h)
        else:
            wx, wy = local(cx, cy, yaw, lx, ly)
            box("%s_Wall%s" % (name, side.replace("+", "P").replace("-", "N")), folder, wx, wy, sx, sy, H, yaw, name)
    if roof: box(name + "_Roof", folder, cx, cy, W + 0.6, D + 0.6, 0.5, yaw, name, zrel=H)
    box(name + "_Floor", folder, cx, cy, W - 2 * t, D - 2 * t, 0.25, yaw, name, zrel=-0.05)

# ---------- village ----------
VILLAGE_PATHS = ["entr_ctr", "street_E", "side_SW", "warehouse", "north", "trail_in", "fort", "descent"]
def clear_of_paths(x, y, r):
    for n in VILLAGE_PATHS:
        if pathd(x, y, n) < PW[n][0] / 2 + r + 2.5: return False
    if math.hypot(x + 80, y - 160) < 20 + r: return False            # square
    if math.hypot(x + 48, y - 192) < 8 + r: return False             # Zarina spot
    if math.hypot(x + 112, y - 112) < 11 + r: return False           # Karim house plot (placed separately)
    return True
street_yaw = yaw_of((20, 140), (112, 118))
houses = []
# along the clear street (both sides), then around the square, north lane and side street
cands = []
for t in [0.18, 0.36, 0.55, 0.74, 0.9]:
    for side in (-1, 1):
        a, b = (-80, 160), (112, 118)
        px, py = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        nx, ny = -(b[1] - a[1]), (b[0] - a[0]); L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        cands.append((px + side * 12.5 * nx, py + side * 12.5 * ny, street_yaw))
for ang in range(0, 360, 30):
    cands.append((-80 + 32 * math.cos(math.radians(ang)), 160 + 32 * math.sin(math.radians(ang)), ang + 90))
for (x, y) in [(-95, 75), (-40, 80), (-35, 40), (-100, 30), (-150, 160), (-160, 225), (-120, 245), (-205, 130), (-170, 110), (30, 190), (60, 175), (-10, 215)]:
    cands.append((x, y, random.uniform(-20, 20)))
for (x, y, yw) in cands:
    W, D = random.choice([(8, 7), (9, 7), (10, 8), (7, 6)])
    r = math.hypot(W, D) / 2
    if not clear_of_paths(x, y, r): continue
    if any(math.hypot(x - h[0], y - h[1]) < h[3] + r + 4 for h in houses): continue
    houses.append((x, y, yw, r, W, D))
    if len(houses) >= 13: break
# make sure one house stands right beside the side street (to collapse later)
sx, sy = -150, 217
nx, ny = 0.67, 0.74
for k, (x, y, yw, r, W, D) in enumerate(houses):
    H = 7.0 if k % 4 == 0 else 4.5           # a few two-story
    group("BO_House_%02d" % (k + 1), x, y, W / 2, D / 2, yw)
    box("BO_House_%02d" % (k + 1), "Env/Village", x, y, W, D, H, yw)
# side-street house (blocks the street when it collapses later), placed 1 m off the 3.5 m street
p = PATHS["side_SW"]; a, b = p[1], p[2]
dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
cx, cy = (a[0] + b[0]) / 2 + nx * (1.75 + 1.0 + 4), (a[1] + b[1]) / 2 + ny * (1.75 + 1.0 + 4)
group("BO_House_SideStreet", cx, cy, 5, 4, yaw_of(a, b)); box("BO_House_SideStreet", "Env/Village", cx, cy, 10, 8, 6.5, yaw_of(a, b))
# headman's (Karim's) house: big two-story, front faces the square
kyaw = yaw_of((-112, 112), (-80, 160))
group("BO_KarimHouse", -114, 108, 7, 6, kyaw); box("BO_KarimHouse", "Env/Village", -114, 108, 14, 12, 8, kyaw)
# east gate: two towers + lintel across the clear street (6 m)
gx, gy = 112, 118; nyaw = street_yaw + 90
for k, s in ((1, -1), (2, 1)):
    x, y = local(gx, gy, nyaw, s * 5.0, 0)
    group("BO_EastGate_Pillar%d" % k, x, y, 1.5, 1.5, street_yaw); box("BO_EastGate_Pillar%d" % k, "Env/Village", x, y, 3, 3, 7, street_yaw)
group("BO_EastGate_Lintel", gx, gy, 6.5, 1.5, nyaw); box("BO_EastGate_Lintel", "Env/Village", gx, gy, 13, 3, 1.5, nyaw, zrel=5.5)
# fort (Baltit-style) on its spur
fyaw = 20
group("BO_Fort", -172, -95, 14, 10, fyaw)
box("BO_Fort_Keep", "Env/Village", -172, -95, 28, 20, 12, fyaw, "BO_Fort")
x, y = local(-172, -95, fyaw, -6, -2); box("BO_Fort_Tower", "Env/Village", x, y, 9, 9, 26, fyaw, "BO_Fort")
# bridge deck (absolute height)
a, b = (168, 507, 18.3), (152, 438, 17.3)
L = math.hypot(b[0] - a[0], b[1] - a[1]); pitch = math.degrees(math.atan2(b[2] - a[2], L))
box("BO_Footbridge_Deck", "Env/Village", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, L + 6, 3, 0.4, yaw_of(a, b), absz=(a[2] + b[2]) / 2 - 0.2, pitch=pitch)
for k, s in ((1, -1.7), (2, 1.7)):
    x, y = local((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, yaw_of(a, b), 0, s)
    box("BO_Footbridge_Rail%d" % k, "Env/Village", x, y, L + 6, 0.15, 1.0, yaw_of(a, b), absz=(a[2] + b[2]) / 2, pitch=pitch)

# ---------- warehouse (hollow, broken side wall = door on the -y side) ----------
wyaw = yaw_of((-190, 90), (-222, 62)) + 90
hollow("BO_Warehouse", "Env/Warehouse", -228, 55, 24, 14, 8, wyaw, door_side="-x", door_w=4.0, door_h=4.0)

# ---------- hut (hollow, door facing the descent) ----------
hollow("BO_BabaHut", "Env/Hut", -384, -124, 10, 8, 4.2, yaw_of((-380, -120), (-330, -80)), door_side="+x", door_w=2.0, door_h=2.6)
box("BO_BabaHut_Chimney", "Env/Hut", *local(-384, -124, yaw_of((-380, -120), (-330, -80)), -4, 2.5), 1.2, 1.2, 6.5, yaw_of((-380, -120), (-330, -80)), "BO_BabaHut")

# ---------- trail shelters: back wall + overhang roof (open toward the trail) ----------
for k, (cx, cy) in enumerate([(-475, 195), (-517, 107), (-548, -10)], 1):
    yw = 0  # open toward +x (valley side), back to the west face
    group("BO_Shelter%d" % k, cx, cy, 4, 4, yw)
    x, y = local(cx, cy, yw, -3.6, 0); box("BO_Shelter%d_Back" % k, "Env/Trail", x, y, 1.5, 8, 4.5, yw, "BO_Shelter%d" % k)
    x, y = local(cx, cy, yw, -1.5, 0); box("BO_Shelter%d_Overhang" % k, "Env/Trail", x, y, 5.5, 8, 1.0, yw, "BO_Shelter%d" % k, zrel=3.2)
    box("BO_Shelter%d_FirePit" % k, "Env/Trail", cx + 0.5, cy, 1.2, 1.2, 0.35, yw, "BO_Shelter%d" % k)

# ---------- cliff path: crumbling section pieces (story actors, separate) ----------
p = PATHS["cliff"]
# 12 m around (397,119): walk along the polyline
def along(pts, s):
    for i in range(len(pts) - 1):
        L = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        if s <= L: t = s / L; return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t, yaw_of(pts[i], pts[i + 1])
        s -= L
    return pts[-1][0], pts[-1][1], 0
s0 = None; acc = 0
for i in range(len(p) - 1):
    L = math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1])
    if p[i][0] <= 397 <= p[i + 1][0]: s0 = acc + L * (397 - p[i][0]) / (p[i + 1][0] - p[i][0])
    acc += L
for k in range(4):
    x, y, yw = along(p, s0 - 6 + 1.5 + 3 * k)
    group("CrumblingLedge_Piece_%d" % (k + 1), x, y, 1.5, 1.2, yw)
    box("CrumblingLedge_Piece_%d" % (k + 1), "Env/CliffPath", x, y, 3.0, 2.4, 0.12, yw)

# ---------- shrine ----------
group("BO_Shrine", 560, 50, 6, 6, 30)
box("BO_Shrine_Plinth", "Env/Shrine", 560, 50, 12, 12, 0.35, 30, "BO_Shrine")
box("BO_Shrine_Altar", "Env/Shrine", 560, 50, 2.2, 1.4, 1.1, 30, "BO_Shrine", zrel=0.35)
for k, (lx, ly) in enumerate([(-5, -5), (5, -5), (5, 5), (-5, 5)], 1):
    x, y = local(560, 50, 30, lx, ly); box("BO_Shrine_Column%d" % k, "Env/Shrine", x, y, 1.2, 1.2, 5.5 - (k % 2) * 2.0, 30, "BO_Shrine", zrel=0.35)

# ---------- dark valley: gate, pedestals, rune features ----------
gyaw = yaw_of((752, -425), (767, -475))          # passage direction
gx, gy = local(752, -425, gyaw, 9, 0)
group("Gate_DarkValley", gx, gy, 1.5, 8, gyaw)
box("Gate_DarkValley", "Env/Gate", gx, gy, 2.0, 12.0, 14.0, gyaw)
for k, s in ((1, -1), (2, 1)):
    x, y = local(gx, gy, gyaw, 0, s * 8.5)
    group("BO_GateFrame%d" % k, x, y, 2, 2.5, gyaw); box("BO_GateFrame%d" % k, "Env/Gate", x, y, 4, 5, 18, gyaw)
group("BO_GateFrame_Top", gx, gy, 2, 11, gyaw); box("BO_GateFrame_Top", "Env/Gate", gx, gy, 4, 22, 3, gyaw, zrel=14)
for k in range(4):
    x = 726 + k * 12; y = -400
    group("SM_GatePedestal_%d" % (k + 1), x, y, 0.8, 0.8, 0); box("SM_GatePedestal_%d" % (k + 1), "Env/Gate", x, y, 1.4, 1.4, 1.2, 0)
# crouch-only overhang (clear height 1.30 m), opening faces the plaza (+y), rune nook at the back
cx, cy, cyw = 803, -436, -90.0
group("BO_CrouchOverhang", cx, cy, 4, 3, cyw)
box("BO_CrouchOverhang_Roof", "Env/Gate", cx, cy, 8, 6, 1.5, cyw, "BO_CrouchOverhang", zrel=1.30)
for k, s in ((1, -1), (2, 1)):
    x, y = local(cx, cy, cyw, 0, s * 2.6); box("BO_CrouchOverhang_Side%d" % k, "Env/Gate", x, y, 8, 0.8, 1.30, cyw, "BO_CrouchOverhang")
x, y = local(cx, cy, cyw, 4.4, 0); box("BO_CrouchOverhang_Back", "Env/Gate", x, y, 0.8, 6, 3.5, cyw, "BO_CrouchOverhang")
box("BO_CrouchOverhang_Cap", "Env/Gate", cx, cy, 8, 6, 2.0, cyw, "BO_CrouchOverhang", zrel=2.8)
# jump path to the rune ledge: gap-free staircase, 7 steps of ~0.79 m (needs a jump each, walking step is 0.45 m)
for k in range(7):
    x0 = 705.3 + 1.7 * k; x1 = x0 + 1.7 + (0.8 if k == 6 else 0.0)
    box("BO_JumpBlock_%d" % (k + 1), "Env/Gate", (x0 + x1) / 2, -447.0, x1 - x0, 2.6, 0.0, 0.0, group="JUMP%d" % (k + 1))
    items[-1]["top_abs"] = 104.0 + 5.5 * (k + 1) / 7.0
# arena: broken pillars around the 45 m circle, gap toward the entrance (+y)
for k, ang in enumerate(range(0, 360, 30)):
    if 55 <= ang <= 125: continue
    x, y = 782 + 23.5 * math.cos(math.radians(ang)), -523 + 23.5 * math.sin(math.radians(ang))
    h = 4 + 6 * random.random()
    group("BO_ArenaPillar_%02d" % (k + 1), x, y, 1.25, 1.25, ang)
    box("BO_ArenaPillar_%02d" % (k + 1), "Env/Arena", x, y, 2.5, 2.5, h, ang)

# ---------- LOC markers (z: ground + 1 m unless absolute) ----------
LOC = {
 "LOC_StartCube": (250, 600), "LOC_FirstApple": (172, 522), "LOC_VillageEntrance": (0, 330), "LOC_VillageCenter": (-80, 160),
 "LOC_ZarinaSpot": (-48, 192), "LOC_KarimHouse": local(-114, 108, kyaw, 9, 0), "LOC_VillageEastGate": (106, 120),
 "LOC_Warehouse": local(-228, 55, wyaw, -16, 0), "LOC_WarehouseInterior": (-228, 55),
 "LOC_ForestEdge": (-20, -150), "LOC_ForestLog_1": (22, -219), "LOC_ForestLog_2": (4, -409), "LOC_ForestLog_3": (-62, -264),
 "LOC_ForestStash": (-130, -420), "LOC_ForestScare": (94, -371),
 "LOC_TrailStart": (-200, 190), "LOC_Shelter_1": (-475, 195), "LOC_Shelter_2": (-517, 107), "LOC_Shelter_3": (-548, -10),
 "LOC_Nightfall": (-566, -51), "LOC_BabaHut": local(-384, -124, yaw_of((-380, -120), (-330, -80)), 8, 0),
 "LOC_HutInterior": (-384, -124), "LOC_HutCarvingWall": local(-384, -124, yaw_of((-380, -120), (-330, -80)), -3.9, 0),
 "LOC_HutDescent": (-330, -80),
 "LOC_CliffPathStart": (140, 122), "LOC_CrumblingSection": (397, 119), "LOC_Rockfall": (273, 141), "LOC_StaffAltar": (560, 50),
 "LOC_GorgeEntrance": (592, -58), "LOC_AmbushEntry": (664.5, -257.5), "LOC_AmbushClearing": (672, -275), "LOC_AmbushExit": (680.5, -292),
 "LOC_ValleyGate": (752, -418), "LOC_Rune_Open": (790, -415), "LOC_Rune_Fight": (700, -440), "LOC_Rune_Crouch": (803, -438),
 "LOC_Rune_Ledge": (722, -447), "LOC_BossArena": (782, -523),
}
LOCABS = {"LOC_Vista_Prologue": (-470, -60, 290), "LOC_Vista_Dawn": (610, 10, 165)}
json.dump(dict(items=items, groups=groups, loc={k: list(v) for k, v in LOC.items()}, locabs={k: list(v) for k, v in LOCABS.items()}), open("blockout.json", "w"), indent=0)
print("houses", len(houses) + 2, "boxes", len(items), "locs", len(LOC) + len(LOCABS))
for h in houses: print("  house", [round(v) for v in h[:2]])

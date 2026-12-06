import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS; TD = "Env/Trail"
hv.clear("Trail_"); hv.clear("BO_Shelter")
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))
pts = L["paths"]["trail"]
# resample 1 m
S = []
for a, b in zip(pts, pts[1:]):
    n = max(1, int(math.dist(a, b)))
    for i in range(n): t = i/n; S.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, (b[0]-a[0])/math.dist(a, b), (b[1]-a[1])/math.dist(a, b)))
S.append((pts[-1][0], pts[-1][1], S[-1][2], S[-1][3]))
def uphill(i):
    x, y, ux, uy = S[i]; nx, ny = -uy, ux
    return (nx, ny) if hv.ground(x+nx*12, y+ny*12) > hv.ground(x-nx*12, y-ny*12) else (-nx, -ny)
def near_path(x, y, r):
    return any(math.hypot(x-p[0], y-p[1]) < r for p in S[::2])
R = random.Random(11)
BOULDER = wild.mesh_by("boulder_01_4k")
def place(path, label, folder, x, y, z, yaw, scale, mats=None, col=True, pitch=0, roll=0):
    """spawn with the mesh's XY bbox centre at x,y"""
    b = unreal.load_asset(path).get_bounding_box(); cx, cy = (b.min.x+b.max.x)/200*scale[0], (b.min.y+b.max.y)/200*scale[1]
    dx, dy = hv.rot(cx, cy, yaw)
    return hv.spawn(path, label, folder, x-dx, y-dy, z, yaw=yaw, scale=scale, mats=mats, collide=col, pitch=pitch, roll=roll)
def cairn(label, folder, x, y, big=1.0):
    g = hv.gmin(x, y, 0.6); z = g - 0.15
    for k, s in enumerate((0.75, 0.6, 0.45, 0.33, 0.22)[: 4 if big < 1.2 else 5]):
        s *= big; hv.spawn(BOULDER, "%s_%d" % (label, k), folder, x + R.uniform(-0.06, 0.06), y + R.uniform(-0.06, 0.06), z, yaw=R.uniform(0, 360),
                           scale=(s, s*0.8, s*0.8), mats=None, collide=(k == 0))
        z += 0.85 * s
# ---- shelters
shel = {}
for a in EAS.get_all_level_actors():
    if a.get_actor_label().startswith("LOC_Shelter_"): shel[a.get_actor_label()] = a
ROCKM = "/Game/HunzaEnv/Materials/MI_Hunza_Rock_"
for name, loc in sorted(shel.items()):
    p = loc.get_actor_location(); px, py = p.x/100, p.y/100
    i = min(range(len(S)), key=lambda k: math.hypot(S[k][0]-px, S[k][1]-py)); qx, qy = S[i][0], S[i][1]
    ux, uy = uphill(i)
    fx, fy = qx + ux*5.0, qy + uy*5.0                       # fire pit
    yaw = math.degrees(math.atan2(-uy, -ux))                # local +x: from back wall toward the path
    gf = hv.gmin(fx, fy, 1.0); f = kit.Frame(fx, fy, gf, yaw, TD + "/Shelters", "Trail_Shelter%s" % name[-1])
    bx, by = f.w(-4.2, 0); gb = hv.gmin(bx, by, 1.5)
    ovz = max(gf, gb) + 3.4
    # back wall: two tall rocks, long axis along local y
    for ly, w in ((-2.0, 1.6), (2.1, 1.5)):
        wx, wy = f.w(-4.4, ly); g = hv.gmin(wx, wy, 1.0); sz = (ovz - g + 0.4) / 2.2
        place(wild.mesh_by("SM_yickafjr_tier_2"), "Trail_Shelter%s_Back%d" % (name[-1], ly > 0), f.folder, wx, wy, g - 0.4, yaw + 90 + R.uniform(-6, 6), (w, 2.2, sz), mats=[ROCKM + "yickafjr"])
    # side pillar (upslope end)
    wx, wy = f.w(-1.6, 3.8); g = hv.gmin(wx, wy, 0.8)
    place(wild.mesh_by("SM_yickafjr_tier_2"), "Trail_Shelter%s_Pillar" % name[-1], f.folder, wx, wy, g - 0.3, yaw + R.uniform(-10, 10), (0.7, 1.4, (ovz - g + 0.3)/2.2), mats=[ROCKM + "yickafjr"])
    # overhang slab
    wx, wy = f.w(-2.7, 0)
    place(wild.mesh_by("SM_yh4kdib_tier_2"), "Trail_Shelter%s_Overhang" % name[-1], f.folder, wx, wy, ovz, yaw, (2.1, 3.0, 2.6), mats=[ROCKM + "yh4kdib"], pitch=-4)
    # fire pit + fire + seats
    f.mesh("/Game/assets/nature/stonepit/stone_fire_pit_4k", 0, 0, 0.0, label="Trail_Shelter%s_FirePit" % name[-1])
    kit.fire(f, 0, 0, 0.1, 0.9, intensity=60.0, radius=1100.0)
    for k, (lx, ly, yw) in enumerate(((-1.7, 0.4, 90), (0.6, -2.2, 0))):
        wx, wy = f.w(lx, ly)
        hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Trail_Shelter%s_Seat%d" % (name[-1], k), f.folder, wx, wy, hv.ground(wx, wy) + 0.15,
                 yaw=yaw + yw, scale=(0.45, 0.55, 0.55), collide=False)
    for k in range(3):                                      # firewood stack against the back wall
        wx, wy = f.w(-3.2, -2.6 + k*0.25)
        hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Trail_Shelter%s_Wood%d" % (name[-1], k), f.folder, wx, wy, hv.ground(wx, wy) + 0.1 + k*0.18,
                 yaw=yaw + 90, scale=(0.22, 0.18, 0.18), collide=False)
    cairn("Trail_Shelter%s_Cairn" % name[-1], f.folder, qx - ux*2.8, qy - uy*2.8, 1.3)
    loc.set_actor_location(unreal.Vector(fx*100 + ux*-150, fy*100 + uy*-150, (hv.ground(fx - ux*1.5, fy - uy*1.5) + 0.1)*100), False, False)
    shel[name] = (fx, fy)
print("shelters", shel)
# ---- cairns, outcrops, edge boulders
nc = no = ne = 0; last_c = -30
for i in range(60, len(S) - 20):
    x, y, ux, uy = S[i]
    if any(math.hypot(x - a[0], y - a[1]) < 14 for a in shel.values() if isinstance(a, tuple)): continue
    hx, hy = uphill(i) if i % 3 == 0 else (hx, hy)
    if i - last_c >= 45:
        cairn("Trail_Cairn%02d" % nc, TD + "/Cairns", x - hx*2.9, y - hy*2.9); nc += 1; last_c = i
    if i % 9 == 0 and R.random() < 0.6:
        d = R.uniform(4.5, 9); ox, oy = x + hx*d + ux*R.uniform(-3, 3), y + hy*d + uy*R.uniform(-3, 3)
        if not near_path(ox, oy, 3.5):
            wild.rock(R, "Trail_Outcrop%03d" % no, TD + "/Outcrops", ox, oy, R.uniform(1.4, 3.0), which=R.choice([0, 1, 2, 3]), sink=0.35, tilt=20); no += 1
    if i % 7 == 0 and R.random() < 0.35:
        d = R.uniform(3.3, 4.2); ox, oy = x - hx*d, y - hy*d
        if not near_path(ox, oy, 3.0):
            wild.rock(R, "Trail_Edge%03d" % ne, TD + "/Edge", ox, oy, R.uniform(0.5, 0.9), which=R.choice([4, 5]), col=False); ne += 1
print("cairns", nc, "outcrops", no, "edge", ne)
# nightfall: tall landmark cairn
for a in EAS.get_all_level_actors():
    if a.get_actor_label() == "LOC_Nightfall":
        p = a.get_actor_location(); i = min(range(len(S)), key=lambda k: math.hypot(S[k][0]-p.x/100, S[k][1]-p.y/100)); x, y = S[i][0], S[i][1]
        hx, hy = uphill(i); cairn("Trail_NightfallCairn", TD + "/Cairns", x - hx*3.2, y - hy*3.2, 1.7)
        a.set_actor_location(unreal.Vector(x*100, y*100, (hv.ground(x, y) + 0.1)*100), False, False)
print("saved", hv.save())

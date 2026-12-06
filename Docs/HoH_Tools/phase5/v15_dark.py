import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS; EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary
DD = "Env/DarkValley"
# ---- materials
BM = {}
for n in ("yickafjr", "yh4ncfz", "yidvbd0", "yh4kdib"):
    dst = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Rock_Black_" + n
    if not EAL.does_asset_exist(dst): EAL.duplicate_asset("/Game/HunzaEnv/Materials/MI_Hunza_Rock_" + n, dst)
    mi = unreal.load_asset(dst)
    MEL.set_material_instance_vector_parameter_value(mi, "Rock_Tint", unreal.LinearColor(0.16, 0.15, 0.17, 1))
    MEL.set_material_instance_vector_parameter_value(mi, "Tint", unreal.LinearColor(0.5, 0.5, 0.52, 1))
    MEL.set_material_instance_scalar_parameter_value(mi, "MountainColorBlend", 0.0)
    MEL.set_material_instance_vector_parameter_value(mi, "Snow Base Color", unreal.LinearColor(0.28, 0.28, 0.29, 1))
    MEL.update_material_instance(mi); EAL.save_asset(dst); BM[n] = dst
DW = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_DeadWood"
if not EAL.does_asset_exist(DW): EAL.duplicate_asset("/Game/HunzaValley/Materials/Kit/MI_HV_Kit_TimberDark", DW)
mi = unreal.load_asset(DW); MEL.set_material_instance_vector_parameter_value(mi, "Tint", unreal.LinearColor(0.09, 0.085, 0.08, 1))
MEL.set_material_instance_scalar_parameter_value(mi, "SnowStrength", 0.15); MEL.set_material_instance_scalar_parameter_value(mi, "Tile_m", 0.8)
MEL.update_material_instance(mi); EAL.save_asset(DW)
print("materials ok")
hv.clear("DV_"); R = random.Random(66)
RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"
def brock(label, folder, x, y, s, z=None, sink=0.3, col=True, which=None, tilt=15):
    n = which or R.choice(["yickafjr", "yh4ncfz", "yidvbd0"])
    return hv.spawn(RK + n, label, folder, x, y, (hv.ground(x, y) if z is None else z) - sink*s, yaw=R.uniform(0, 360), pitch=R.uniform(-tilt, tilt),
                    roll=R.uniform(-tilt, tilt), scale=(s, s, s*R.uniform(0.7, 1.2)), mats=[BM[n]], collide=col)
BT = "/Game/assets/trees/tree2/barrenTree"; LOG = "/Game/assets/nature/trunk/dead_tree_trunk_02_4k"
def deadtree(label, folder, x, y, s):
    return hv.spawn(BT, label, folder, x, y, hv.ground(x, y) - 0.3, yaw=R.uniform(0, 360), pitch=R.uniform(-8, 8), roll=R.uniform(-8, 8), scale=(s, s, s*R.uniform(0.9, 1.25)), mats=[DW])
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))
pts = L["paths"]["dark"] + L["paths"]["gate"][1:2]
S = []
for a, b in zip(pts, pts[1:]):
    n = max(1, int(math.dist(a, b))); ux, uy = (b[0]-a[0])/math.dist(a, b), (b[1]-a[1])/math.dist(a, b)
    for i in range(n): S.append((a[0] + ux*i, a[1] + uy*i, ux, uy))
def pathd(x, y): return min(math.hypot(x - p[0], y - p[1]) for p in S[::2])
CX, CY = 672.0, -275.0
gorge = lambda x, y: y > -232 and y < -50                   # the slot between the shrine pad and the clearing
# ---- gorge walls: black outcrops both sides, floor scatter
nw = nf = 0
for i in range(10, len(S)):
    x, y, ux, uy = S[i]; nx, ny = -uy, ux; gz = hv.ground(x, y)
    if math.hypot(x - CX, y - CY) < 22: continue
    if i % 4 == R.randint(0, 3):
        for side in (-1, 1):
            h = R.uniform(1.5, 14.0); d = 2.0
            while d < 16 and hv.ground(x + nx*side*d, y + ny*side*d) < gz + h: d += 0.5
            if d < 16 and hv.ground(x + nx*side*(d + 1.0), y + ny*side*(d + 1.0)) >= gz + h + 0.5:
                s = R.uniform(0.8, 2.0); wx, wy = x + nx*side*(d + 0.15*s), y + ny*side*(d + 0.15*s)
                brock("DV_GorgeWall%03d" % nw, DD + "/Gorge", wx, wy, s, z=gz + h - 0.9*s, sink=0, col=False, tilt=25); nw += 1
    if i % 3 == 0 and gorge(x, y):
        for side in (-1, 1):
            if R.random() < 0.5:
                d = R.uniform(2.4, 3.2); wx, wy = x + nx*side*d, y + ny*side*d
                if R.random() < 0.75: brock("DV_GorgeStone%03d" % nf, DD + "/Gorge", wx, wy, R.uniform(0.12, 0.35), sink=0.2, col=False, tilt=30)
                else: hv.spawn(LOG, "DV_GorgeBranch%03d" % nf, DD + "/Gorge", wx, wy, hv.ground(wx, wy) + 0.05, yaw=R.uniform(0, 360), scale=(0.35, 0.25, 0.25), mats=[DW], collide=False)
                nf += 1
print("gorge wall", nw, "floor", nf)
# ---- entrance arch across the slot
gx, gy = 592.0, -58.0
i = min(range(len(S)), key=lambda k: math.hypot(S[k][0]-gx, S[k][1]-gy)); x, y, ux, uy = S[i]; gz = hv.ground(x, y)
yaw = math.degrees(math.atan2(uy, ux)) + 90
hv.spawn(RK + "yh4kdib", "DV_GorgeArch", DD + "/Gorge", x - 1.5*(-uy)*0 , y, gz + 11.0, yaw=yaw, pitch=0, roll=8, scale=(4.0, 1.6, 4.0), mats=[BM["yh4kdib"]])
for k, side in enumerate((-1, 1)):
    wx, wy = x + (-uy)*side*4.6, y + ux*side*4.6
    hv.spawn(RK + "yickafjr", "DV_GorgeGatePillar%d" % k, DD + "/Gorge", wx, wy, hv.ground(x, y) - 0.5, yaw=math.degrees(math.atan2(uy, ux)) + R.uniform(-5, 5),
             roll=-side*6, scale=(2.2, 1.6, 3.4), mats=[BM["yickafjr"]])
# ---- dark valley stretch: dead trees + boulders where the valley opens (outside the slot)
nt = nb = 0
for k in range(900):
    x, y = R.uniform(600, 760), R.uniform(-380, -170)
    d = pathd(x, y); r = math.hypot(x - CX, y - CY)
    if d < 4.0 or (r < 13) or gorge(x, y) and d < 10: continue
    if wild.slope(x, y) > 35: continue
    if R.random() < 0.35 and nt < 150: deadtree("DV_DeadTree%03d" % nt, DD + "/Trees", x, y, R.uniform(0.07, 0.14)); nt += 1
    elif R.random() < 0.25 and nb < 120: brock("DV_Boulder%03d" % nb, DD + "/Rocks", x, y, R.uniform(0.4, 1.6), col=R.random() < 0.5); nb += 1
print("dead trees", nt, "boulders", nb)
# ---- ambush clearing: ring with two openings
def ang_of(px, py): return math.degrees(math.atan2(py - CY, px - CX)) % 360
a_in = ang_of(645, -212); a_out = ang_of(712, -355)
def in_gap(a): return min(abs((a - a_in + 180) % 360 - 180), abs((a - a_out + 180) % 360 - 180)) < 24
nr = 0
for k in range(60):
    a = k*6 + R.uniform(-2, 2)
    if in_gap(a): continue
    r = R.uniform(13.5, 18.5); x, y = CX + r*math.cos(math.radians(a)), CY + r*math.sin(math.radians(a))
    if k % 3 == 0: deadtree("DV_Ambush_Tree%02d" % nr, DD + "/Ambush", x, y, R.uniform(0.09, 0.15))
    else: brock("DV_Ambush_Rock%02d" % nr, DD + "/Ambush", x, y, R.uniform(0.7, 1.8), tilt=20)
    nr += 1
# ruined ring wall arc + broken pillar stumps (old ruins)
Rf = kit.Frame(CX, CY, hv.ground(CX, CY), 0, DD + "/Ruins", "DV_Ruin")
for k in range(9):
    a = 200 + k*11
    if in_gap(a): continue
    x, y = 12.2*math.cos(math.radians(a)), 12.2*math.sin(math.radians(a)); wx, wy = Rf.w(x, y)
    h = R.uniform(0.5, 1.6); g = hv.ground(wx, wy) - Rf.z
    Rf.box(x, y, g - 0.4, g + h, 2.3, 0.7, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneDark_Ash", yaw=a + 90 + R.uniform(-4, 4))
for k, a in enumerate((40, 150, 330)):
    x, y = 11.0*math.cos(math.radians(a)), 11.0*math.sin(math.radians(a)); wx, wy = Rf.w(x, y); g = hv.ground(wx, wy) - Rf.z
    Rf.box(x, y, g - 0.3, g + 0.35, 1.2, 1.2, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneDark_Ash"); Rf.cyl(x, y, g + 0.35, g + R.uniform(1.0, 2.2), 0.8, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneGrey_Ash")
# exit-side watch-post ruin at the gorge mouth
Wp = kit.Frame(658, -238, hv.ground(658, -238), 25, DD + "/Ruins", "DV_Post")
kit.wall_x(Wp, -2.5, 2.5, 3.5, -0.4, 2.2, 0.6, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneDark_Ash", [(0.5, 1.4, -0.4, 1.6)])
Wp.box(4.0, 1.0, -0.4, 1.0, 0.6, 4.0, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneDark_Ash"); Wp.box(2.0, -1.5, -0.2, 0.3, 2.0, 0.5, "/Game/HunzaValley/Materials/DarkValley/MI_HV_Kit_StoneGrey_Ash", pitch=8, roll=12, col=False)
# markers
locs = {a.get_actor_label(): a for a in EAS.get_all_level_actors() if a.get_actor_label() in ("LOC_AmbushEntry", "LOC_AmbushExit", "LOC_AmbushClearing", "LOC_GorgeEntrance")}
def put(n, x, y): locs[n].set_actor_location(unreal.Vector(x*100, y*100, (hv.ground(x, y) + 0.1)*100), False, False)
put("LOC_AmbushClearing", CX, CY)
put("LOC_AmbushEntry", CX + 15*math.cos(math.radians(a_in)), CY + 15*math.sin(math.radians(a_in)))
put("LOC_AmbushExit", CX + 15*math.cos(math.radians(a_out)), CY + 15*math.sin(math.radians(a_out)))
put("LOC_GorgeEntrance", x if False else gx, gy)
print("entry/exit angles", round(a_in), round(a_out), "saved", hv.save())

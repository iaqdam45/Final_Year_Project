import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, vdata, wild
for m in (hv, kit, vdata, wild): importlib.reload(m)
EAS = hv.EAS
for p in ("Forest_", "FBlock_"): hv.clear(p)
R = random.Random(55)
FP = {"forest_in": [(-60, 28), (-50, -40), (-30, -100), (-20, -150)],
      "forest": [(-20, -150), (15, -205), (35, -245), (85, -290), (112, -338), (88, -382), (40, -405), (-8, -410), (-50, -378), (-68, -325), (-62, -262), (-45, -205), (-20, -150)],
      "stash": [(-57, -356), (-95, -390), (-130, -420)]}
def pdist(x, y):
    best = (1e9, None, None)
    for n, pts in FP.items():
        for a, b in zip(pts, pts[1:]):
            d, q, dv = vdata.seg_d(x, y, a, b)
            if d < best[0]: best = (d, q, dv)
    return best
LOGS = {}
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l in ("LOC_ForestLog_1", "LOC_ForestLog_2", "LOC_ForestLog_3", "LOC_ForestScare", "LOC_ForestStash"):
        p = a.get_actor_location(); LOGS[l] = (p.x/100, p.y/100)
print(LOGS)
# pine/aspen materials
PINE = "/Game/DZ_Assets/DZ_Trees/Meshes/Pine/SM_Pine_1"; ASP = "/Game/DZ_Assets/DZ_Trees/Meshes/Aspen/SM_Columnar_Aspen_1"
pine_m = unreal.load_asset(PINE)
PM = []
for s in pine_m.static_materials:
    sn = str(s.material_slot_name); cand = wild.find_mi("MI_HZF_Pine_" + sn, "/Game/HunzaEnv")
    PM.append(cand)
print("pine slots", [str(s.material_slot_name) for s in pine_m.static_materials], [c and c.split("/")[-1] for c in PM])
popl = {"Leaves_Big": "/Game/HunzaValley/Materials/Foliage/MI_HV_Poplar_Leaves_Big", "Leaves_Small": "/Game/HunzaValley/Materials/Foliage/MI_HV_Poplar_Leaves_Small"}
AM = [popl.get(str(s.material_slot_name)) for s in unreal.load_asset(ASP).static_materials]
FD = "Env/Forest"
# ---- choke points: rock walls along the path + rock wings with hidden blockers
nr = 0; chokes = []
for name in ("LOC_ForestLog_1", "LOC_ForestLog_2", "LOC_ForestLog_3"):
    lx, ly = LOGS[name]; d, q, dv = pdist(lx, ly); L = math.hypot(*dv); ux, uy = dv[0]/L, dv[1]/L; nx, ny = -uy, ux
    cx, cy = q; chokes.append((cx, cy))
    tag = name[-1]
    for s in (-1, 1):
        for t in range(-12, 13, 2):
            x, y = cx + ux*t + nx*s*(2.6 + R.uniform(0, 0.5)), cy + uy*t + ny*s*(2.6 + R.uniform(0, 0.5))
            wild.rock(R, "Forest_Choke%s_Rock%02d" % (tag, nr), FD + "/Chokepoints", x, y, R.uniform(1.1, 1.6), which=R.choice([0, 2, 4, 5])); nr += 1
        wild.blocker("FBlock_Choke%s_Side%d" % (tag, s), FD + "/Blockers", cx - ux*13 + nx*s*2.9, cy - uy*13 + ny*s*2.9, cx + ux*13 + nx*s*2.9, cy + uy*13 + ny*s*2.9)
        # wing: from the wall outward, perpendicular to the path, 25 m
        x0, y0 = cx + nx*s*2.9, cy + ny*s*2.9; x1, y1 = cx + nx*s*28, cy + ny*s*28
        wild.blocker("FBlock_Choke%s_Wing%d" % (tag, s), FD + "/Blockers", x0, y0, x1, y1)
        k = 3.5
        while k < 28:
            x, y = cx + nx*s*k + R.uniform(-0.8, 0.8), cy + ny*s*k + R.uniform(-0.8, 0.8)
            if R.random() < 0.65: wild.rock(R, "Forest_Choke%s_Wing%02d" % (tag, nr), FD + "/Chokepoints", x, y, R.uniform(1.3, 2.2)); nr += 1
            else:
                hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Forest_Choke%s_Trunk%02d" % (tag, nr), FD + "/Chokepoints", x, y, hv.ground(x, y) + 0.3,
                         yaw=math.degrees(math.atan2(ny, nx)) + R.uniform(-25, 25), scale=(1.6, 1.3, 1.3)); nr += 1
            k += 2.6
print("choke rocks", nr)
# ---- trees + undergrowth
nt = nu = 0
x = -137.0
while x < 165:
    y = -480.0
    x += 7.0
    if nt + nu > 3000: raise SystemExit("safety cap hit")
    while y < -120:
        px, py = x + R.uniform(-2.5, 2.5), y + R.uniform(-2.5, 2.5); y += 7.0
        d, q, dv = pdist(px, py)
        if d < 3.6: continue
        if math.hypot(px - LOGS["LOC_ForestScare"][0], py - LOGS["LOC_ForestScare"][1]) < 11: continue
        if math.hypot(px - LOGS["LOC_ForestStash"][0], py - LOGS["LOC_ForestStash"][1]) < 5: continue
        if any(math.hypot(px - a, py - b) < 4.5 for a, b in chokes) or d > 70: continue
        if wild.slope(px, py) > 38: continue
        r = R.random()
        if r < 0.72 * min(1.0, 1.25 - d/90):
            g = hv.ground(px, py); k = R.random()
            if k < 0.62: hv.spawn(PINE, "Forest_Pine%04d" % nt, FD + "/Trees", px, py, g - 0.3, yaw=R.uniform(0, 360), scale=(s := R.uniform(0.55, 1.0),)*3, mats=PM)
            elif k < 0.8: hv.spawn(ASP, "Forest_Poplar%04d" % nt, FD + "/Trees", px, py, g - 0.3, yaw=R.uniform(0, 360), scale=(s := R.uniform(0.75, 1.05),)*3, mats=AM)
            elif k < 0.9: hv.spawn("/Game/DZ_Assets/DZ_Trees/Meshes/Cork_Oak/SM_Cork_Oak_1", "Forest_Oak%04d" % nt, FD + "/Trees", px, py, g - 0.3, yaw=R.uniform(0, 360), scale=(s := R.uniform(0.4, 0.6),)*3)
            else: hv.spawn("/Game/assets/trees/tree2/barrenTree", "Forest_Dead%04d" % nt, FD + "/Trees", px, py, g - 0.2, yaw=R.uniform(0, 360), scale=(s := R.uniform(0.05, 0.08),)*3)
            nt += 1
        elif r < 0.9 and d > 2.6:
            g = hv.ground(px, py); k = R.random()
            if k < 0.5: hv.spawn(PINE, "Forest_Sapling%04d" % nu, FD + "/Undergrowth", px, py, g - 0.1, yaw=R.uniform(0, 360), scale=(R.uniform(0.1, 0.22),)*3, mats=PM, collide=False)
            elif k < 0.8: wild.rock(R, "Forest_Stone%04d" % nu, FD + "/Undergrowth", px, py, R.uniform(0.3, 0.7), col=False)
            else: hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Forest_Log%04d" % nu, FD + "/Undergrowth", px, py, g + 0.1, yaw=R.uniform(0, 360), scale=(R.uniform(0.8, 1.4),)*3, collide=False)
            nu += 1
print("trees", nt, "undergrowth", nu)
# ---- clearing (scare spot): fallen trunk seat + ring of stones; stash nook: big rock + roots
sx, sy = LOGS["LOC_ForestScare"]
hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Forest_Clearing_Trunk", FD + "/Clearing", sx + 6, sy + 2, hv.ground(sx + 6, sy + 2) + 0.2, yaw=70, scale=(2.0, 1.6, 1.6))
for i in range(5): wild.rock(R, "Forest_Clearing_Rock%d" % i, FD + "/Clearing", sx + 9*math.cos(i*1.3), sy + 9*math.sin(i*1.3), R.uniform(0.6, 1.0))
tx, ty = LOGS["LOC_ForestStash"]
wild.rock(R, "Forest_Stash_Rock", FD + "/Stash", tx - 2.5, ty - 2.0, 2.4, which=0, tilt=5)
hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Forest_Stash_Roots", FD + "/Stash", tx + 1.5, ty - 2.5, hv.ground(tx, ty) + 0.4, yaw=30, scale=(1.4, 1.5, 1.5))
# fog banks
for i, (fx, fy) in enumerate(((20, -260), (60, -360), (-40, -330), (-100, -410))):
    lf = EAS.spawn_actor_from_class(unreal.LocalFogVolume, unreal.Vector(fx*100, fy*100, (hv.ground(fx, fy) + 6)*100), unreal.Rotator())
    lf.set_actor_label("Forest_Fog_%d" % i); lf.set_folder_path(FD + "/Fog"); lf.set_actor_scale3d(unreal.Vector(55/2.56, 55/2.56, 14/2.56))
    c = lf.get_component_by_class(unreal.LocalFogVolumeComponent); c.set_editor_property("radial_fog_extinction", 0.6); c.set_editor_property("height_fog_extinction", 0.35)
# LOC z snap
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith("LOC_Forest"):
        p = a.get_actor_location()
        if l in ("LOC_ForestLog_1", "LOC_ForestLog_2", "LOC_ForestLog_3"):
            d, q, dv = pdist(p.x/100, p.y/100); x, y = q
        else: x, y = p.x/100, p.y/100
        a.set_actor_location(unreal.Vector(x*100, y*100, (hv.ground(x, y) + 0.1)*100), False, False)
json.dump({"chokes": chokes, "logs": LOGS}, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4/forest.json", "w"))
print("saved", hv.save())

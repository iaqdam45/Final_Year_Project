import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
for p in ("Rockfall_", "FallenTree", "Drift_", "Ruin_"): hv.clear(p)
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
R = random.Random(5)
AR = unreal.AssetRegistryHelpers.get_asset_registry()
def mesh_by(name):
    for a in AR.get_assets(unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "StaticMesh")], package_paths=["/Game/Fab", "/Game/assets/nature"], recursive_paths=True)):
        if str(a.asset_name) == name: return str(a.package_name)
ROCKS = [(mesh_by("SM_yickafjr_tier_2"), "MI_Hunza_Rock_yickafjr"), (mesh_by("SM_yh4ncfz_tier_2"), "MI_Hunza_Rock_yh4ncfz"),
         (mesh_by("SM_yidvbd0_tier_2"), "MI_Hunza_Rock_yidvbd0"), (mesh_by("SM_yh4kdib_tier_2"), "MI_Hunza_Rock_yh4kdib"),
         (mesh_by("boulder_01_4k"), None), (mesh_by("namaqualand_boulder_02_4k"), None)]
print([r[0].split("/")[-1] if r[0] else None for r in ROCKS])
def rock(label, x, y, s, folder="Env/Village/StormDamage"):
    m, mi = R.choice(ROCKS)
    a = hv.spawn(m, label, folder, x, y, hv.ground(x, y) - 0.25*s, yaw=R.uniform(0, 360), pitch=R.uniform(-15, 15), roll=R.uniform(-15, 15),
                 scale=(s, s, s*R.uniform(0.7, 1.1)), mats=["/Game/HunzaEnv/Materials/" + mi] if mi else None)
    return a
# rockfall: a debris fan that came down the slope behind houses 07/09 (north side of the street)
n = 0
for i in range(26):
    ang = R.uniform(-0.5, 0.5); dist = R.uniform(0, 22)
    x, y = 76 + dist*math.sin(ang)*0.9 + R.uniform(-6, 6), 98 - dist*0.55 + R.uniform(-3, 3)
    s = R.uniform(0.6, 1.6) if i > 5 else R.uniform(1.6, 2.4)
    if vdata.path_clear(x, y, 0) > 2.2 * s: rock("Rockfall_%02d" % n, x, y, s); n += 1
# a boulder that came through House_09's back wall
h9 = [h for h in H if h["label"] == "House_09"][0]
rock("Rockfall_House09", h9["x"] + 1.5, h9["y"] - 3.0, 1.9); n += 1
# fallen poplar beside the square (snapped by the storm), kept off every path
ASP = "/Game/DZ_Assets/DZ_Trees/Meshes/Aspen/SM_Columnar_Aspen_1"
placed = False
for cx, cy, yaw in ((-112, 140, 200), (-50, 120, 160), (-25, 215, 120), (-118, 200, 250), (40, 185, 10)):
    ux, uy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    if all(vdata.path_clear(cx + ux*t, cy + uy*t, 0) > 1.0 for t in range(0, 22, 2)) and \
       all(math.hypot(cx + ux*t - a, cy + uy*t - b) > c for t in range(0, 22, 2) for a, b, c in foot[:60]):
        a = hv.spawn(ASP, "FallenTree_Poplar", "Env/Village/StormDamage", cx, cy, hv.ground(cx, cy) + 0.3, yaw=yaw, pitch=-86)
        hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "FallenTree_Stump", "Env/Village/StormDamage", cx - ux*0.3, cy - uy*0.3, hv.ground(cx, cy) - 0.1, yaw=yaw, scale=(0.35, 1.4, 1.4), pitch=80)
        print("fallen tree at", cx, cy); placed = True; break
if not placed: print("no spot for fallen tree")
# ruined stone house (storm-wrecked) on the entrance approach, with rubble
rx, ry = -20, 208
if vdata.path_clear(rx, ry, 0) > 7:
    hv.spawn("/Game/Fab/Abandoned_House/abandoned_house/StaticMeshes/abandoned_house", "Ruin_House_01", "Env/Village/StormDamage", rx, ry, hv.gmin(rx, ry, 4) - 0.3, yaw=R.uniform(0, 360), scale=(0.5, 0.5, 0.6))
    for i in range(6): rock("Ruin_Rubble_%d" % i, rx + R.uniform(-6, 6), ry + R.uniform(-6, 6), R.uniform(0.4, 0.8))
# snow drifts on the shaded (north) side of buildings and walls
SN = "/Game/MWLandscapeAutoMaterial/Meshes/Cover/SM_MWAM_Snow"
for i, h in enumerate(H):
    r = math.radians(h["yaw"]); nx, ny = -math.sin(r), math.cos(r)     # local +y
    side = -1 if ny > 0 else 1                                          # pick the side facing north (-Y)
    x, y = h["x"] + nx*side*(h["d"]/2 + 1.2), h["y"] + ny*side*(h["d"]/2 + 1.2)
    if vdata.path_clear(x, y, 0) > 1.5:
        hv.spawn(SN, "Drift_%02d" % i, "Env/Village/Snow", x, y, hv.ground(x, y) - 0.2, yaw=h["yaw"] + R.uniform(-8, 8), scale=(R.uniform(26, 34), R.uniform(9, 13), R.uniform(6, 9)), collide=False)
for i in range(14):
    x, y = R.uniform(-150, 110), R.uniform(80, 250)
    if vdata.path_clear(x, y, 0) > 2 and all(math.hypot(x-a, y-b) > c for a, b, c in foot):
        hv.spawn(SN, "Drift_f%02d" % i, "Env/Village/Snow", x, y, hv.ground(x, y) - 0.2, yaw=R.uniform(0, 360), scale=(R.uniform(15, 25), R.uniform(10, 16), R.uniform(4, 7)), collide=False)
print("rocks", n, "saved", hv.save())

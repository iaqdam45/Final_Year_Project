import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
for p in ("Poplar_", "Orchard_", "YardTree_", "Rockfall_", "FallenTree", "Drift_"): hv.clear(p)
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
R = random.Random(21)
def clear_of(x, y, r):
    return vdata.path_clear(x, y, 0) > r and all(math.hypot(x-a, y-b) > c + r for a, b, c in foot)
ASP = "/Game/DZ_Assets/DZ_Trees/Meshes/Aspen/SM_Columnar_Aspen_1"
HZ = "/Game/HunzaEnv/Materials/"
def find_mi(name):
    r = unreal.AssetRegistryHelpers.get_asset_registry().get_assets(unreal.ARFilter(package_paths=["/Game/HunzaEnv"], recursive_paths=True))
    for a in r:
        if str(a.asset_name) == name: return str(a.package_name)
mis = {k: find_mi(k) for k in ("MI_HZF_Aspen_Leaves_Big_1", "MI_HZF_Aspen_Leaves_Small_7", "MI_HZF_Col_Aspen_Trunk_1", "MI_HZF_Aspen_Branches_Small_2", "MI_HZF_Aspen_Dead_Twigs", "MI_HZF_Aspen_Cut")}
asp = unreal.load_asset(ASP); slots = [str(s.material_slot_name) for s in asp.static_materials]
def asp_mats():
    out = []
    for s in slots:
        sl = s.lower()
        if "leaves" in sl or "leaf" in sl: out.append(mis["MI_HZF_Aspen_Leaves_Big_1"] if "big" in sl else mis["MI_HZF_Aspen_Leaves_Small_7"])
        elif "trunk" in sl or "bark" in sl: out.append(mis["MI_HZF_Col_Aspen_Trunk_1"])
        elif "branch" in sl: out.append(mis["MI_HZF_Aspen_Branches_Small_2"])
        elif "twig" in sl: out.append(mis["MI_HZF_Aspen_Dead_Twigs"])
        elif "cut" in sl: out.append(mis["MI_HZF_Aspen_Cut"])
        else: out.append(None)
    return out
AM = asp_mats(); print("aspen slots", slots, [m and m.split("/")[-1] for m in AM])
n = {"pop": 0, "orch": 0, "yard": 0}
def tree(mesh, label, folder, x, y, s, mats=None, sink=0.3):
    a = hv.spawn(mesh, label, folder, x, y, hv.gmin(x, y, 0.8) - sink, yaw=R.uniform(0, 360), scale=(s, s, s * R.uniform(0.95, 1.08)))
    if mats:
        for i, m in enumerate(mats):
            if m: a.static_mesh_component.set_material(i, unreal.load_asset(m))
    foot.append((x, y, 1.2))
    return a
# poplar rows: warehouse path, entrance path, along the terrace top
for pn, off, sp in (("warehouse", 5.0, 7.0), ("entr_ctr", 6.0, 8.0), ("trail_in", 5.5, 9.0)):
    pts = vdata.PATHS[pn]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L; t = 4.0
        while t < L:
            for s in (1, -1):
                x, y = a[0] + ux*t - uy*s*off + R.uniform(-0.6, 0.6), a[1] + uy*t + ux*s*off + R.uniform(-0.6, 0.6)
                if math.hypot(x+80, y-160) > 22 and math.hypot(x+228, y-55) > 16 and clear_of(x, y, 0.8):
                    tree(ASP, "Poplar_%03d" % n["pop"], "Env/Village/Trees/Poplars", x, y, R.uniform(0.85, 1.1), AM); n["pop"] += 1
            t += sp
x = -300
while x < 40:                                                              # poplar line along the top terrace edge
    y = 348 + R.uniform(-1.5, 1.5)
    if clear_of(x, y, 1.0): tree(ASP, "Poplar_%03d" % n["pop"], "Env/Village/Trees/Poplars", x, y, R.uniform(0.85, 1.1), AM); n["pop"] += 1
    x += 8.5
# bare orchards (apricot / apple / walnut stand-ins) on the terraces
BT = "/Game/assets/trees/tree2/barrenTree"
for (x0, x1, y0, y1) in ((-270, -175, 362, 425), (-130, -45, 385, 452)):
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            px, py = x + R.uniform(-2, 2), y + R.uniform(-2, 2)
            if R.random() < 0.8 and clear_of(px, py, 2.0):
                tree(BT, "Orchard_%03d" % n["orch"], "Env/Village/Trees/Orchards", px, py, R.uniform(0.065, 0.09), sink=0.2); n["orch"] += 1
            x += 10.5
        y += 10.5
# yard trees inside the village (bare fruit trees + a few walnuts)
for i in range(60):
    if n["yard"] >= 16: break
    px, py = R.uniform(-140, 105), R.uniform(95, 235)
    if clear_of(px, py, 3.0):
        if R.random() < 0.7: tree(BT, "YardTree_%02d" % n["yard"], "Env/Village/Trees/Yard", px, py, R.uniform(0.06, 0.08), sink=0.2)
        else: tree("/Game/DZ_Assets/DZ_Trees/Meshes/Cork_Oak/SM_Cork_Oak_1", "YardTree_%02d" % n["yard"], "Env/Village/Trees/Yard", px, py, R.uniform(0.55, 0.7))
        n["yard"] += 1
print(n)
json.dump(foot, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json", "w"))
print("saved", hv.save())

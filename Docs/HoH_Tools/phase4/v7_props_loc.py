import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
EAS = hv.EAS
hv.clear("VProp_")
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
R = random.Random(8)
acts = list(EAS.get_all_level_actors())
# trees too close to the warehouse breach / doors get removed
for a in acts:
    l = a.get_actor_label()
    if l.startswith(("Poplar_", "YardTree_")):
        p = a.get_actor_location()
        if min(math.hypot(p.x/100 - bx, p.y/100 - by) for bx, by in ((-225.1, 66.1), (-237.5, 65.9), (-228, 55))) < 6.5: EAS.destroy_actor(a); print("removed", l)
def spot(h, side_off):
    r = math.radians(h["yaw"]); ex = (math.cos(r), math.sin(r))
    s = R.choice((-1, 1)); x = h["x"] + ex[0]*s*(h["w"]/2 + side_off); y = h["y"] + ex[1]*s*(h["w"]/2 + side_off)
    return x, y
def ok(x, y, r): return vdata.path_clear(x, y, 0) > r and all(math.hypot(x-a, y-b) > c - 0.6 for a, b, c in foot[:60] if (a, b) != (x, y))
n = {"wood": 0, "hay": 0, "cart": 0}
for h in H:
    if h["label"] in ("House_10", "House_13"): continue
    # firewood stack against the side wall
    x, y = spot(h, 0.9)
    if ok(x, y, 1.5):
        f = kit.Frame(x, y, hv.ground(x, y), h["yaw"] + 90, "Env/Village/Props", "VProp_Wood%02d" % n["wood"])
        rows = R.randint(3, 5)
        for rz in range(rows):
            for k in range(6 - (rz % 2)):
                f.cyl(-1.25 + k*0.5 + (rz % 2)*0.25, 0, 0.0 + rz*0.42, 1.6 + rz*0.42 - 0.0, 0.45, "Timber", pitch=90, col=False) if False else \
                f.box(-1.25 + k*0.5 + (rz % 2)*0.25, 0, rz*0.42 - 0.05, rz*0.42 + 0.4, 0.42, 1.6, "TimberDark" if (k+rz) % 3 == 0 else "Timber", col=False)
        f.box(0, 0, -0.1, rows*0.42, 3.0, 1.6, "Timber", col=True).set_actor_hidden_in_game(True)
        n["wood"] += 1
    # hay pile on some flat roofs / yards
    if R.random() < 0.35:
        x, y = spot(h, 3.0)
        if ok(x, y, 2.0):
            g = hv.ground(x, y)
            for k in range(3):
                hv.spawn("/Engine/BasicShapes/Sphere", "VProp_Hay%02d_%d" % (n["hay"], k), "Env/Village/Props", x + R.uniform(-0.6, 0.6), y + R.uniform(-0.6, 0.6), g - 0.2,
                         scale=(R.uniform(1.6, 2.2), R.uniform(1.4, 2.0), R.uniform(1.0, 1.4)), mats=["/Game/HunzaValley/Materials/Kit/MI_HV_Kit_Thatch"])
            n["hay"] += 1
# two carts: in yards near the square and the entrance (off the paths)
for cx, cy in ((-102, 182), (-12, 250), (-60, 135), (40, 165)):
    if n["cart"] >= 2: break
    if not ok(cx, cy, 2.0): continue
    yaw = R.uniform(0, 360); f = kit.Frame(cx, cy, hv.ground(cx, cy), yaw, "Env/Village/Props", "VProp_Cart%d" % n["cart"])
    f.box(0, 0, 0.55, 0.75, 2.4, 1.3, "Timber")
    for s in (-1, 1): f.box(0, s*0.62, 0.75, 1.15, 2.4, 0.08, "Timber")
    for s in (-1, 1): f.cyl(0, s*0.78, 0.0, 0.1, 1.1, "TimberDark", roll=90)
    for s in (-1, 1): f.box(2.1, s*0.45, 0.45, 0.55, 2.2, 0.1, "TimberDark", pitch=-12)
    n["cart"] += 1
print(n)
# ---- LOC_ markers for the village + warehouse
L = {a.get_actor_label(): a for a in EAS.get_all_level_actors() if a.get_actor_label().startswith("LOC_")}
kh = [h for h in H if h["label"] == "KarimHouse"][0]
new = {"LOC_VillageCenter": (-80, 160), "LOC_KarimHouse": tuple(kh["door"]), "LOC_VillageEastGate": (106, 120),
       "LOC_Warehouse": (-224.0, 67.5), "LOC_WarehouseInterior": (-228.6, 56.5), "LOC_VillageEntrance": (0, 330)}
for k, (x, y) in new.items():
    if k in L:
        z = hv.ground(x, y) + 0.1
        if k == "LOC_WarehouseInterior": z = 84.05 + 0.2 + 0.1
        L[k].set_actor_location(unreal.Vector(x*100, y*100, z*100), False, False); print(k, round(x, 1), round(y, 1), round(z, 1))
for k in ("LOC_SideStreetHouse", "LOC_WarehouseMainDoors"):
    if k not in L:
        x, y = ((-159.5, 222.5) if k == "LOC_SideStreetHouse" else (-237.5, 65.9))
        a = EAS.spawn_actor_from_class(unreal.TargetPoint, unreal.Vector(x*100, y*100, (hv.ground(x, y) + 0.1)*100), unreal.Rotator())
        a.set_actor_label(k); a.set_folder_path("Locations"); print("added", k)
print("saved", hv.save())

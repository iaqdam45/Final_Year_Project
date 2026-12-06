import sys, math, random, unreal, array; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; world = unreal.EditorLevelLibrary.get_editor_world(); R = random.Random(707); V = unreal.Vector
src = open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/gen_valley.py").read()
ns = {}; exec(src[src.index("PATHS = {"):src.index("# Valley zones")], ns); PATHS, PW = ns["PATHS"], ns["PW"]
MA = open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p6/cache_ma.bin", "rb").read()
def mk(x, y, c):
    i, j = int(round(x + 1008)), int(round(y + 1008)); return MA[(j*2048 + i)*4 + c] if 0 <= i < 2048 and 0 <= j < 2048 else 0
MI = {"Dirt": "/Game/HunzaEnv/Decals/MI_Hunza_Decal_Dirt", "Wet": "/Game/HunzaEnv/Decals/MI_Hunza_Decal_Wet", "PathEdge": "/Game/HunzaEnv/Decals/MI_Hunza_Decal_PathEdge",
      "Frost": "/Game/HunzaValley/Decals/MI_HV_Decal_Frost", "Cracks": "/Game/HunzaValley/Decals/MI_HV_Decal_Cracks", "CracksAsh": "/Game/HunzaValley/Decals/MI_HV_Decal_Cracks_Ash"}
MI = {k: unreal.load_asset(v) for k, v in MI.items()}
FOLD = {"start_a": "Village", "start_b": "Village", "entr_ctr": "Village", "street_E": "Village", "side_SW": "Village", "warehouse": "Village", "north": "Village", "fort": "Village",
        "forest_in": "Forest", "forest": "Forest", "stash": "Forest", "trail_in": "Trail", "trail": "Trail", "descent": "Hut", "cliff": "CliffPath", "gorge": "DarkValley", "to_gate": "DarkValley", "gate_pass": "Gate"}
hv.clear("Decal_")
def top(x, y):
    r = unreal.SystemLibrary.line_trace_single(world, V(x*100, y*100, (hv.ground(x, y) + 15)*100), V(x*100, y*100, (hv.ground(x, y) - 2)*100), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    if r is None: return hv.ground(x, y), None
    t = r.to_tuple(); return t[4].z/100, t[9]
N = {}
def decal(kind, area, x, y, length, width, yaw=None, depth=1.2, on_struct=False):
    z, hit = top(x, y)
    if hit is not None and not isinstance(hit, (unreal.LandscapeProxy, unreal.InstancedFoliageActor)) and not on_struct:
        f = str(hit.get_folder_path())
        if not ("Trees" in f or "Undergrowth" in f): return None
    yaw = R.uniform(0, 360) if yaw is None else yaw
    a = EAS.spawn_actor_from_class(unreal.DecalActor, V(x*100, y*100, z*100), unreal.Rotator(roll=0, pitch=-90, yaw=yaw))
    N[kind] = N.get(kind, 0) + 1; a.set_actor_label("Decal_%s_%03d" % (kind, N[kind])); a.set_folder_path("Env/%s/Decals" % area)
    c = a.decal; c.set_decal_material(MI[kind]); c.set_editor_property("decal_size", V(depth*100, width*50, length*50))
    c.set_editor_property("fade_screen_size", 0.0015); c.set_editor_property("sort_order", {"PathEdge": 0, "Dirt": 1, "Wet": 2, "Frost": 3}.get(kind, 4))
    return a
# path edges + trodden dirt + frost along every path
for n, pts in PATHS.items():
    hw = PW[n][0]/2; area = FOLD[n]
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a[:2], b[:2]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L; yaw = math.degrees(math.atan2(uy, ux)); t = R.uniform(2, 8)
        while t < L - 2:
            px, py = a[0] + ux*t, a[1] + uy*t; zz = a[2] + (b[2]-a[2])*t/L
            if n != "cliff" and n != "gate_pass":
                for s in (-1, 1):
                    if R.random() < 0.7: decal("PathEdge", area, px - uy*s*(hw + 0.2), py + ux*s*(hw + 0.2), R.uniform(4, 7), R.uniform(1.2, 2.0), yaw + R.uniform(-6, 6))
            if area in ("Village", "Forest", "Trail", "Hut") and R.random() < 0.35:
                decal("Dirt", area, px + R.uniform(-1, 1), py + R.uniform(-1, 1), R.uniform(3, 6), R.uniform(2, 3.5), yaw + R.uniform(-20, 20))
            if (zz > 135 or area in ("CliffPath", "Hut", "DarkValley")) and R.random() < 0.45:
                s = R.choice((-1, 1)); o = R.uniform(0, hw + 2.5)
                decal("Frost", area, px - uy*s*o, py + ux*s*o, R.uniform(3, 6), R.uniform(2.5, 4.5))
            t += R.uniform(9, 13)
# wet: riverbanks near the village reach + footbridge, irrigation channels, gorge floor
nw = 0
for _ in range(4000):
    x, y = R.uniform(-450, 450), R.uniform(330, 640)
    if mk(x, y, 2) > 150 and nw < 70:
        if decal("Wet", "Village", x, y, R.uniform(4, 9), R.uniform(3, 6)): nw += 1
ch = [a for a in EAS.get_all_level_actors() if str(a.get_folder_path()) == "Env/Village/Irrigation"]
for a in ch[::14]:
    p = a.get_actor_location(); decal("Wet", "Village", p.x/100 + R.uniform(-1, 1), p.y/100 + R.uniform(-1, 1), R.uniform(2.5, 4.5), R.uniform(1.5, 2.5))
for n in ("gorge", "to_gate"):
    pts = PATHS[n]
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a[:2], b[:2]); t = 5
        while t < L:
            px, py = a[0] + (b[0]-a[0])*t/L, a[1] + (b[1]-a[1])*t/L; decal("Wet", "DarkValley", px + R.uniform(-2, 2), py + R.uniform(-2, 2), R.uniform(3, 6), R.uniform(2, 4)); t += R.uniform(18, 30)
# location dirt: square, shelters, hut door, warehouse breach, east gate, fort
L_ = {a.get_actor_label(): a.get_actor_location() for a in EAS.get_all_level_actors() if a.get_actor_label().startswith("LOC_")}
def at(n): p = L_[n]; return p.x/100, p.y/100
for i in range(10):
    r = 17*math.sqrt(R.random()); t = R.uniform(0, 6.283); decal("Dirt", "Village", -80 + r*math.cos(t), 160 + r*math.sin(t), R.uniform(5, 9), R.uniform(4, 7))
for n, area in (("LOC_Shelter_1", "Trail"), ("LOC_Shelter_2", "Trail"), ("LOC_Shelter_3", "Trail"), ("LOC_BabaHut", "Hut"), ("LOC_Warehouse", "Warehouse"), ("LOC_VillageEastGate", "Village"), ("LOC_KarimHouse", "Village"), ("LOC_ForestStash", "Forest")):
    x, y = at(n)
    for k in range(3): decal("Dirt", area, x + R.uniform(-2.5, 2.5), y + R.uniform(-2.5, 2.5), R.uniform(3, 5), R.uniform(2.5, 4))
# cracks: gate plaza, arena, shrine platform, warehouse floor
for i in range(9): decal("CracksAsh", "Gate", R.uniform(730, 775), R.uniform(-425, -400), R.uniform(3, 6), None or R.uniform(3, 6), depth=0.8, on_struct=True)
decal("CracksAsh", "Arena", 782, -523, 11, 11, depth=0.8, on_struct=True)
for i in range(10):
    r = R.uniform(5, 19); t = R.uniform(0, 6.283); s = R.uniform(3, 7); decal("CracksAsh", "Arena", 782 + r*math.cos(t), -523 + r*math.sin(t), s, s, depth=0.8, on_struct=True)
for i in range(5):
    r = R.uniform(1, 7); t = R.uniform(0, 6.283); s = R.uniform(2, 4); decal("Cracks", "Shrine", 560 + r*math.cos(t), 50 + r*math.sin(t), s, s, depth=0.8, on_struct=True)
wx, wy = at("LOC_WarehouseInterior")
for i in range(3): decal("Cracks", "Warehouse", wx + R.uniform(-4, 4), wy + R.uniform(-4, 4), R.uniform(2, 3.5), R.uniform(2, 3.5), depth=0.6, on_struct=True)
print(N, "saved", hv.save())

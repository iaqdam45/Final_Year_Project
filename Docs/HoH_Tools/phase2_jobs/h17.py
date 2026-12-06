import unreal, json, math
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
w = unreal.EditorLevelLibrary.get_editor_world()
D = json.load(open(r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh\blockout.json"))
PRE = ("BO_", "LOC_", "Gate_DarkValley", "SM_GatePedestal_", "CrumblingLedge_", "StartCube")
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith(PRE) or isinstance(a, unreal.PlayerStart): EAS.destroy_actor(a)
land = [a for a in EAS.get_all_level_actors() if isinstance(a, unreal.Landscape)]
ign = [a for a in EAS.get_all_level_actors() if not isinstance(a, unreal.Landscape)]
def g(x, y):
    hit = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(x * 100, y * 100, 200000), unreal.Vector(x * 100, y * 100, -20000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, ign, unreal.DrawDebugTrace.NONE, True)
    return hit.to_tuple()[4].z / 100.0 if hit else None
def local(cx, cy, yaw, lx, ly):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return cx + lx * c - ly * s, cy + lx * s + ly * c
cube = unreal.load_asset("/Engine/BasicShapes/Cube")
gz = {}
def footprint(x, y, rx, ry, yaw):
    pts = [(x, y)] + [local(x, y, yaw, sx * rx, sy * ry) for sx in (-1, 0, 1) for sy in (-1, 0, 1) if (sx, sy) != (0, 0)]
    hs = [g(px, py) for px, py in pts]; hs = [h for h in hs if h is not None]
    return min(hs), max(hs), hs[0]
for name, gr in D["groups"].items():
    gmin, gmax, gc = footprint(gr["x"], gr["y"], gr["rx"], gr["ry"], gr["yaw"])
    if name == "BO_CrouchOverhang": gmax = gc
    if name.startswith(("Gate_", "BO_GateFrame", "CrumblingLedge_")): gmin, gmax = gc, gc
    gz[name] = (gmin - 0.4, gmax)
fp = {}
for it in D["items"]:
    if it.get("top_abs") is not None: fp[it["label"]] = footprint(it["x"], it["y"], it["sx"] / 2, it["sy"] / 2, it["yaw"])
locz = {k: g(x, y) for k, (x, y) in D["loc"].items()}
sx, sy = D["loc"]["LOC_StartCube"]; sg = g(sx, sy)
n = 0; report = []
for it in D["items"]:
    if it.get("absz") is not None:
        zc = it["absz"]; sz = it["sz"]
    elif it.get("top_abs") is not None:
        gmin, gmax, gc = fp[it["label"]]
        base = gmin - 0.4; sz = it["top_abs"] - base; zc = base + sz / 2
    else:
        base, gmax = gz[it["group"]]
        if it["label"].endswith("_Floor"): bot, top = base, gmax + 0.2
        elif it["zrel"] == 0: bot, top = base, gmax + it["sz"]
        else: bot = gmax + it["zrel"]; top = bot + it["sz"]
        sz = top - bot; zc = (bot + top) / 2
    a = EAS.spawn_actor_from_object(cube, unreal.Vector(it["x"] * 100, it["y"] * 100, zc * 100), unreal.Rotator(roll=0.0, pitch=it.get("pitch", 0.0), yaw=it["yaw"]))
    a.set_actor_label(it["label"]); a.set_folder_path(it["folder"])
    a.set_actor_scale3d(unreal.Vector(it["sx"], it["sy"], sz)); n += 1
    if it["label"].startswith(("BO_JumpBlock", "BO_CrouchOverhang_Roof", "Gate_", "SM_Gate")): report.append((it["label"], round(zc - sz / 2, 2), round(zc + sz / 2, 2)))
# start cube + player start
sc = EAS.spawn_actor_from_object(cube, unreal.Vector(sx * 100, sy * 100, (sg - 0.45) * 100), unreal.Rotator(0, 0, 0))
sc.set_actor_label("StartCube"); sc.set_folder_path("Locations"); sc.set_actor_scale3d(unreal.Vector(2, 2, 1))
sc.set_actor_hidden_in_game(True); sc.static_mesh_component.set_collision_profile_name("NoCollision")
ps = EAS.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(sx * 100, sy * 100, (sg + 1.0) * 100), unreal.Rotator(roll=0.0, pitch=0.0, yaw=-135.0))
ps.set_folder_path("Locations")
# LOC markers
for k, (x, y) in D["loc"].items():
    z = locz[k]
    if k == "LOC_Rune_Ledge": z = max(z, 109.5)
    t = EAS.spawn_actor_from_class(unreal.TargetPoint, unreal.Vector(x * 100, y * 100, (z + 1.0) * 100), unreal.Rotator(0, 0, 0))
    t.set_actor_label(k); t.set_folder_path("Locations")
for k, (x, y, z) in D["locabs"].items():
    t = EAS.spawn_actor_from_class(unreal.TargetPoint, unreal.Vector(x * 100, y * 100, z * 100), unreal.Rotator(0, 0, 0))
    t.set_actor_label(k); t.set_folder_path("Locations")
print("boxes", n, "start ground", round(sg, 2))
for r in report: print(r)
print("crouch/ledge loc z", round(locz["LOC_Rune_Crouch"], 2), round(locz["LOC_Rune_Ledge"], 2))
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

import sys, importlib, math, json, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, wild; importlib.reload(hv)
EAS = hv.EAS; EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary; AT = unreal.AssetToolsHelpers.get_asset_tools()
world = unreal.EditorLevelLibrary.get_editor_world(); FD = "/Game/HunzaValley/Foliage"
D = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p6/placements.json")); R = random.Random(66)
# ---- dark scree material
dst = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Rock_Black_yievaeu"
if not EAL.does_asset_exist(dst): EAL.duplicate_asset("/Game/HunzaEnv/Materials/MI_Hunza_Rock_yievaeu", dst)
mi = unreal.load_asset(dst)
MEL.set_material_instance_vector_parameter_value(mi, "Rock_Tint", unreal.LinearColor(0.16, 0.15, 0.17, 1)); MEL.set_material_instance_vector_parameter_value(mi, "Tint", unreal.LinearColor(0.5, 0.5, 0.52, 1))
MEL.set_material_instance_scalar_parameter_value(mi, "MountainColorBlend", 0.0); MEL.set_material_instance_vector_parameter_value(mi, "Snow Base Color", unreal.LinearColor(0.28, 0.28, 0.29, 1))
MEL.update_material_instance(mi); EAL.save_asset(dst)
HE = "/Game/HunzaEnv/Materials/"; RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"; DV = "/Game/HunzaValley/Materials/DarkValley/"
PINE = "/Game/DZ_Assets/DZ_Trees/Meshes/Pine/SM_Pine_1"; ASP = "/Game/DZ_Assets/DZ_Trees/Meshes/Aspen/SM_Columnar_Aspen_1"
ELD = "/Game/Fab/Megascans/Plants/Elderberry_wfzobb2ia/Medium/wfzobb2ia_tier_2/StaticMeshes/SM_wfzobb2ia_Var"
pm = [wild.find_mi("MI_HZF_Pine_" + str(s.material_slot_name), "/Game/HunzaEnv") for s in unreal.load_asset(PINE).static_materials]
pop = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "Poplar_000"][0]; POPM = [m.get_path_name() for m in pop.static_mesh_component.get_materials()]
orc = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "Orchard_000"][0]; ORCM = [m.get_path_name() for m in orc.static_mesh_component.get_materials()]
ELDM = [wild.find_mi("MI_HZF_wfzobb2ia", "/Game/HunzaEnv"), wild.find_mi("MI_HZF_wfzobb2ia_Billboard", "/Game/HunzaEnv")]
DW = DV + "MI_HV_Kit_DeadWood"
# kind: rock (size = metres, scaled from mesh xy extent, sink = fraction of height) or plant (size = scale, sink = metres)
FT = {
 "Juniper":   (PINE, pm, "plant", True, (0, 0)), "SlopeAspen": (ASP, POPM, "plant", True, (0, 0)),
 "Shrub_A":   (ELD + "A", ELDM, "plant", False, (18000, 24000)), "Shrub_C": (ELD + "C", ELDM, "plant", False, (18000, 24000)), "Shrub_E": (ELD + "E", ELDM, "plant", False, (18000, 24000)),
 "Boulder_yickafjr": (RK + "yickafjr", [HE + "MI_Hunza_Rock_yickafjr"], "rock", True, (0, 0)), "Boulder_yickafjr_Dark": (RK + "yickafjr", [DV + "MI_HV_Rock_Black_yickafjr"], "rock", True, (0, 0)),
 "Boulder_yh4ncfz": (RK + "yh4ncfz", [HE + "MI_Hunza_Rock_yh4ncfz"], "rock", True, (0, 0)), "Boulder_yh4ncfz_Dark": (RK + "yh4ncfz", [DV + "MI_HV_Rock_Black_yh4ncfz"], "rock", True, (0, 0)),
 "Boulder_yidvbd0": (RK + "yidvbd0", [HE + "MI_Hunza_Rock_yidvbd0"], "rock", True, (0, 0)), "Boulder_yidvbd0_Dark": (RK + "yidvbd0", [DV + "MI_HV_Rock_Black_yidvbd0"], "rock", True, (0, 0)),
 "Boulder_b01": ("/Game/assets/nature/rock/rock1/boulder_01_4k", None, "rock", True, (0, 0)), "Boulder_b01_Dark": ("/Game/assets/nature/rock/rock1/boulder_01_4k", [DV + "MI_HV_Rock_Black_yidvbd0"], "rock", True, (0, 0)),
 "Boulder_lime": ("/Game/Fab/Megascans/3D/Limestone_Rocks_ubqxai2da/Medium/ubqxai2da_tier_2/StaticMeshes/ubqxai2da_tier_2", None, "rock", True, (0, 0)),
 "Boulder_lime_Dark": ("/Game/Fab/Megascans/3D/Limestone_Rocks_ubqxai2da/Medium/ubqxai2da_tier_2/StaticMeshes/ubqxai2da_tier_2", [DV + "MI_HV_Rock_Black_yh4kdib"], "rock", True, (0, 0)),
 "Scree_Volcanic": ("/Game/Fab/Megascans/3D/Tundra_Icelandic_Rock_Boulder_Volcanic_Small_56_yievaeu/Medium/SM_yievaeu_tier_2/StaticMeshes/SM_yievaeu_tier_2", [HE + "MI_Hunza_Rock_yievaeu"], "rock", False, (9000, 12000)),
 "Scree_Volcanic_Dark": ("/Game/Fab/Megascans/3D/Tundra_Icelandic_Rock_Boulder_Volcanic_Small_56_yievaeu/Medium/SM_yievaeu_tier_2/StaticMeshes/SM_yievaeu_tier_2", [dst], "rock", False, (9000, 12000)),
 "Scree_Slab": ("/Game/Fab/Megascans/3D/Limestone_Rocks_ubqwdheda/Medium/ubqwdheda_tier_2/StaticMeshes/ubqwdheda_tier_2", None, "rock", False, (9000, 12000)),
 "Scree_Slab_Dark": ("/Game/Fab/Megascans/3D/Limestone_Rocks_ubqwdheda/Medium/ubqwdheda_tier_2/StaticMeshes/ubqwdheda_tier_2", [DV + "MI_HV_Rock_Black_yh4kdib"], "rock", False, (9000, 12000)),
 "Scree_Stone": ("/Game/MWLandscapeAutoMaterial/Meshes/Cover/SM_MWAM_StoneB", None, "rock", False, (7000, 9000)),
 "DeadTree": ("/Game/assets/trees/tree2/barrenTree", [DW], "plant", True, (0, 0)), "DeadLog": ("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", [DW], "plant", False, (20000, 26000)),
 "Twigs": ("/Game/Fab/Twig_V4_PBR/twig_4_max/StaticMeshes/twig_4_max", [DW], "plant", False, (5000, 7000)),
}
SINK = {"Boulder": 0.3, "Scree_Volcanic": 0.3, "Scree_Slab": 0.35, "Scree_Stone": 0.3}
fts = {}
for n, (mesh, mats, kind, col, cull) in FT.items():
    p = FD + "/FT_HV_" + n
    ft = unreal.load_asset(p) if EAL.does_asset_exist(p) else AT.create_asset("FT_HV_" + n, FD, unreal.FoliageType_InstancedStaticMesh, unreal.FoliageType_InstancedStaticMeshFactory())
    m = unreal.load_asset(mesh); ft.set_editor_property("mesh", m)
    ft.set_editor_property("override_materials", [unreal.load_asset(x) if x else None for x in mats] if mats else [])
    ft.set_editor_property("cull_distance", unreal.Int32Interval(cull[0], cull[1]))
    ft.set_editor_property("cast_shadow", not n.startswith(("Scree_Stone", "Twigs")))
    ft.set_editor_property("receives_decals", True)
    bi = ft.get_editor_property("body_instance")
    bi.set_editor_property("collision_profile_name", "BlockAll" if col else "NoCollision"); bi.set_editor_property("collision_enabled", unreal.CollisionEnabled.QUERY_AND_PHYSICS if col else unreal.CollisionEnabled.NO_COLLISION)
    ft.set_editor_property("body_instance", bi)
    EAL.save_asset(p, only_if_is_dirty=False)
    b = m.get_bounding_box(); fts[n] = (ft, kind, max(b.max.x - b.min.x, b.max.y - b.min.y)/100, (b.max.z - b.min.z)/100, b.min.z/100)
    unreal.InstancedFoliageActor.remove_all_instances(world, ft)
# fast landscape ground lookup
LC = hv._lcomps(); BK = {}
for c in LC:
    for i in range(int(c[0]//64) - 1, int(c[1]//64) + 2):
        for j in range(int(c[2]//64) - 1, int(c[3]//64) + 2): BK.setdefault((i, j), []).append(c)
def ground(x, y):
    for x0, x1, y0, y1, k in BK.get((int(x//64), int(y//64)), ()):
        if x0 - 0.01 <= x <= x1 + 0.01 and y0 - 0.01 <= y <= y1 + 0.01:
            r = k.line_trace_component(unreal.Vector(x*100, y*100, 200000), unreal.Vector(x*100, y*100, -200000), True, False, False)
            if r: return r[0].z/100.0
    return None
def blocked(x, y, g):
    r = unreal.SystemLibrary.line_trace_single(world, unreal.Vector(x*100, y*100, (g + 25)*100), unreal.Vector(x*100, y*100, (g - 0.5)*100), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    if r is None: return False
    t = r.to_tuple(); a = t[9]
    if a is None or isinstance(a, unreal.LandscapeProxy) or isinstance(a, unreal.InstancedFoliageActor): return False
    f = str(a.get_folder_path())
    return not ("Trees" in f or "Undergrowth" in f) and t[4].z/100 > g + 0.15
V = unreal.Vector
def xform(n, x, y, yaw, size, tilt, sink, align, gx, gy):
    ft, kind, ext, hgt, zmin = fts[n]; g = ground(x, y)
    if g is None or blocked(x, y, g): return None
    if kind == "rock":
        s = size/ext; sz = s*R.uniform(0.75, 1.1); scale = V(s, s*R.uniform(0.8, 1.15), sz)
        z = g - next((v for k, v in SINK.items() if n.startswith(k)), 0.3)*hgt*sz - zmin*sz; af = 0.6 if n.startswith("Boulder") else 1.0
    else:
        scale = V(size, size, size); z = g - sink; af = 1.0 if align else 0.0
    nx, ny = -gx*af + R.uniform(-1, 1)*math.tan(math.radians(tilt))*0.7, -gy*af + R.uniform(-1, 1)*math.tan(math.radians(tilt))*0.7
    up = V(nx, ny, 1.0); up.normalize() if hasattr(up, "normalize") else None
    fwd = V(math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0)
    rot = unreal.MathLibrary.make_rot_from_zx(up, fwd)
    return unreal.Transform(V(x*100, y*100, z*100), rot, scale)
counts = {}; skipped = 0
for n, lst in D["foliage"].items():
    groups = {}
    for i, p in enumerate(lst):
        nn = n if n != "Shrub" else "Shrub_" + "ACE"[i % 3]
        t = xform(nn, *p)
        if t is None: skipped += 1; continue
        groups.setdefault(nn, []).append(t)
    for nn, ts in groups.items():
        unreal.InstancedFoliageActor.add_instances(world, fts[nn][0], ts); counts[nn] = len(ts)
print(counts, "skipped (structure/none)", skipped)
for a in EAS.get_all_level_actors():
    if isinstance(a, unreal.InstancedFoliageActor): a.set_folder_path("Env/Landscape")
# ---- poplar rows + orchards (actors, like Phase 4)
hv.clear("Poplar_P6_"); hv.clear("Orchard_P6_"); np_ = no = 0
for i, (x, y, yaw, s) in enumerate(D["actors"]["poplar"]):
    g = ground(x, y)
    if g is None or blocked(x, y, g): continue
    hv.spawn(ASP, "Poplar_P6_%03d" % i, "Env/Village/Trees/Poplars", x, y, g - 0.3, yaw=yaw, scale=(s, s, s*R.uniform(0.95, 1.08)), mats=POPM); np_ += 1
for i, (x, y, yaw, s) in enumerate(D["actors"]["orchard"]):
    g = ground(x, y)
    if g is None or blocked(x, y, g): continue
    hv.spawn("/Game/assets/trees/tree2/barrenTree", "Orchard_P6_%03d" % i, "Env/Village/Trees/Orchards", x, y, g - 0.2, yaw=yaw, scale=(s, s, s), mats=ORCM); no += 1
print("poplars", np_, "orchard", no, "saved", hv.save())

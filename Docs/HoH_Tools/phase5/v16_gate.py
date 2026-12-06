import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS; EAL = unreal.EditorAssetLibrary
R = random.Random(14)
hv.clear("Gate_"); hv.clear("BO_GateFrame")
YAW = -73.0; GX, GY = 755.0 + math.cos(math.radians(YAW))*-6.5, -434.0 + math.sin(math.radians(YAW))*-6.5   # gate moved 6.5 m out of the slot onto the plaza edge
GZ = hv.ground(GX, GY)
BLK = "/Game/HunzaValley/Materials/DarkValley/MI_HV_Rock_Black_"
RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"
# ---- door leaves (local x = through the gate toward the arena, y = across)
Dr = kit.Frame(GX, GY, GZ, YAW, "Env/Gate", "Gate_Door")
parts = [Dr.box(0, 0, -0.3, 0.0, 1.2, 12.0, "Stone_dark")]                              # first = pivot piece (bottom centre)
for s in (-1, 1):
    yc = s*3.02
    parts.append(Dr.box(0, yc, 0, 13.5, 1.2, 5.96, "Stone_dark"))                       # leaf
    for z in (0.4, 3.2, 7.0 + 2.6, 12.6):                                                # horizontal carved bands (plaza face)
        parts.append(Dr.box(-0.66, yc, z, z + 0.25, 0.12, 5.6, "Stone_grey", col=False))
    for e in (-2.75, 2.75): parts.append(Dr.box(-0.66, yc + e, 0.4, 12.85, 0.12, 0.25, "Stone_grey", col=False))   # vertical edge bands
    for z0, z1 in ((0.8, 2.9), (10.0, 12.3)):                                            # recessed panels
        parts.append(Dr.box(-0.63, yc, z0, z1, 0.06, 4.2, "Stone_warm", col=False))
# round rune emblem across the seam
for k in range(20):
    a = k*18; y, z = 2.3*math.cos(math.radians(a)), 7.0 + 2.3*math.sin(math.radians(a))
    parts.append(Dr.box(-0.68, y, z - 0.22, z + 0.22, 0.12, 0.62, "Stone_grey", roll=-a, col=False))
for k in range(8):
    a = k*45 + 22.5; y, z = 1.2*math.cos(math.radians(a)), 7.0 + 1.2*math.sin(math.radians(a))
    parts.append(Dr.box(-0.7, y, z - 0.3, z + 0.3, 0.1, 0.18, "Stone_warm", roll=-a, col=False))
parts.append(Dr.box(-0.7, 0, 6.55, 7.45, 0.12, 0.9, "Stone_warm", col=False))
SMS = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
base = "/Game/HunzaValley/Meshes/Gate/SM_HV_Gate_DarkValley"; pkg = base; k = 2
while EAL.does_asset_exist(pkg): pkg = base + "_%d" % k; k += 1
opts = unreal.MergeStaticMeshActorsOptions()
opts.set_editor_property("base_package_name", pkg); opts.set_editor_property("destroy_source_actors", True)
opts.set_editor_property("spawn_merged_actor", True); opts.set_editor_property("new_actor_label", "Gate_DarkValley")
ms = opts.get_editor_property("mesh_merging_settings"); ms.set_editor_property("merge_physics_data", True); ms.set_editor_property("pivot_type", unreal.MeshPivotType.CUSTOM if hasattr(unreal, "MeshPivotType") else type(ms.get_editor_property("pivot_type")).CUSTOM); ms.set_editor_property("custom_pivot_location", unreal.Vector(GX*100, GY*100, GZ*100))
opts.set_editor_property("mesh_merging_settings", ms)
res = SMS.merge_static_mesh_actors(parts, opts)
gate = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "Gate_DarkValley"][0]
gate.set_folder_path("Env/Gate"); EAL.save_asset(pkg)
gm = gate.static_mesh_component.static_mesh; bs = gm.get_editor_property("body_setup"); ag = bs.get_editor_property("agg_geom")
print("gate", pkg, gate.get_actor_location(), "boxes", len(ag.get_editor_property("box_elems")), "convex", len(ag.get_editor_property("convex_elems")))
# ---- carved frame
Fr = kit.Frame(GX, GY, GZ, YAW, "Env/Gate/Frame", "Gate_Frame")
for s in (-1, 1):
    Fr.box(0, s*7.3, -1.0, 15.0, 3.2, 2.6, "Stone_dark")
    for z in (0.0, 1.0): Fr.box(-1.65, s*7.3, z, z + 0.3, 0.14, 2.8, "Stone_grey", col=False)
    for z in (5.0, 9.5, 13.6): Fr.box(-1.65, s*7.3, z, z + 0.2, 0.14, 2.8, "Stone_warm", col=False)
    Fr.box(0, s*7.3, 15.0, 15.6, 3.6, 3.0, "Stone_grey")                                 # capital
Fr.box(0, 0, 15.6, 18.6, 3.4, 18.4, "Stone_dark"); Fr.box(-0.2, 0, 18.6, 19.2, 3.9, 19.2, "Stone_grey")
Fr.box(-1.75, 0, 16.2, 18.0, 0.14, 14.0, "Stone_warm", col=False)                        # lintel relief band
for k in range(9): Fr.box(-1.85, -6.0 + k*1.5, 16.6, 17.6, 0.12, 0.5, "Stone_grey", col=False)   # carved glyph blocks
Fr.box(0, 0, 19.2, 21.0, 3.0, 6.0, "Stone_dark"); Fr.box(-1.55, 0, 19.6, 20.6, 0.12, 4.0, "Stone_warm", col=False)   # crown
Fr.box(0.6, 0, -0.35, 0.02, 4.0, 12.4, "Stone_grey")                                     # threshold (flush)
# black rock cladding sinking the frame into the cliff
for k in range(40):
    s = R.choice((-1, 1)); y = s*R.uniform(8.5, 16); z = R.uniform(-1, 20); x = R.uniform(-0.5, 4)
    wx, wy = Fr.w(x, y)
    if hv.ground(wx, wy) < GZ + 2 and z < 4: continue
    n = R.choice(["yickafjr", "yh4ncfz", "yidvbd0"]); sc = R.uniform(1.0, 2.6)
    hv.spawn(RK + n, "Gate_Clad%02d" % k, "Env/Gate/Frame", wx, wy, GZ + z - sc, yaw=R.uniform(0, 360), pitch=R.uniform(-20, 20), roll=R.uniform(-20, 20),
             scale=(sc, sc, sc), mats=[BLK + n], collide=False)
for k in range(10):
    y = R.uniform(-9, 9); wx, wy = Fr.w(R.uniform(0, 4), y)
    n = R.choice(["yickafjr", "yh4ncfz"]); sc = R.uniform(1.6, 3.0)
    hv.spawn(RK + n, "Gate_CladTop%02d" % k, "Env/Gate/Frame", wx, wy, GZ + 20 + R.uniform(-0.5, 2), yaw=R.uniform(0, 360), pitch=R.uniform(-15, 15),
             scale=(sc, sc, sc*0.8), mats=[BLK + n], collide=False)
# ---- pedestals: stone + base slab; jump steps + crouch overhang: stone, renamed Rune_*
A = {a.get_actor_label(): a for a in EAS.get_all_level_actors()}
mg, md, mw = kit.M("Stone_grey"), kit.M("Stone_dark"), kit.M("Stone_warm")
blocks = []
for i in range(1, 5):
    p = A["SM_GatePedestal_%d" % i]; p.static_mesh_component.set_material(0, mg); l = p.get_actor_location()
    Pb = kit.Frame(l.x/100, l.y/100, hv.ground(l.x/100, l.y/100), 0, "Env/Gate/Pedestals", "Gate_PedestalBase%d" % i)
    Pb.box(0, 0, -0.3, 0.2, 2.0, 2.0, "Stone_dark"); Pb.box(0, 0, 1.55 - (hv.ground(l.x/100, l.y/100) - 104.0) + 0.0, 1.65, 1.55, 1.55, "Stone_dark", col=False)
    blocks.append((l.x/100, l.y/100, 1.6))
for a in list(EAS.get_all_level_actors()):
    l = a.get_actor_label()
    if l.startswith("BO_JumpBlock_"): a.set_actor_label("Rune_JumpStep_" + l.split("_")[-1]); a.set_folder_path("Env/Gate/RuneLedge")
    elif l.startswith("BO_CrouchOverhang_"): a.set_actor_label("Rune_CrouchOverhang_" + l.split("_")[-1]); a.set_folder_path("Env/Gate/RuneCrouch")
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith("Rune_JumpStep_"): a.static_mesh_component.set_material(0, mw)
    if l.startswith("Rune_CrouchOverhang_"): a.static_mesh_component.set_material(0, md)
    if l.startswith(("Rune_JumpStep_", "Rune_CrouchOverhang_")):
        o, e = a.get_actor_bounds(False); blocks.append((o.x/100, o.y/100, max(e.x, e.y)/100 + 0.6))
# rocks dressing the crouch outcrop (on top only, never below the roof)
co = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "Rune_CrouchOverhang_Cap"][0]; o, e = co.get_actor_bounds(False)
for k in range(6):
    wx, wy = o.x/100 + R.uniform(-e.x, e.x)/100, o.y/100 + R.uniform(-e.y, e.y)/100; n = R.choice(["yickafjr", "yh4ncfz"]); sc = R.uniform(0.8, 1.5)
    hv.spawn(RK + n, "Gate_CrouchRock%d" % k, "Env/Gate/RuneCrouch", wx, wy, (o.z + e.z)/100 - 0.3*sc, yaw=R.uniform(0, 360), scale=(sc, sc, sc*0.7), mats=[BLK + n], collide=False)
# ---- paving (thin, no collision) on the flat plaza
P0 = kit.Frame(GX, GY, GZ, YAW, "Env/Gate/Plaza", "Gate_Pave")
nt = 0
for ix in range(-14, -1):
    for iy in range(-8, 9):
        if R.random() < 0.14: continue
        x, y = ix*2.1 + R.uniform(-0.1, 0.1), iy*2.1 + R.uniform(-0.1, 0.1); wx, wy = P0.w(x, y); g = hv.ground(wx, wy)
        if abs(g - 104.0) > 0.3 or any(math.hypot(wx - bx, wy - by) < br + 0.4 for bx, by, br in blocks): continue
        P0.box(x, y, g - GZ - 0.06, g - GZ + R.uniform(0.0, 0.04), 2.0, 2.0, R.choice(["Stone_grey", "Stone_grey", "Stone_dark"]), yaw=R.uniform(-3, 3), col=False); nt += 1
# ---- rune spots: carved discs
for n in ("LOC_Rune_Open", "LOC_Rune_Fight", "LOC_Rune_Crouch", "LOC_Rune_Ledge"):
    l = A[n].get_actor_location(); x, y = l.x/100, l.y/100
    g = hv.ground(x, y) if n != "LOC_Rune_Ledge" else max(hv.ground(x, y), 109.5)
    Rn = kit.Frame(x, y, g, 0, "Env/Gate/Runes", "Gate_" + n[4:])
    Rn.cyl(0, 0, -0.1, 0.05, 1.9, "Stone_grey", col=False)
    for k in range(12):
        a = k*30; Rn.box(0.72*math.cos(math.radians(a)), 0.72*math.sin(math.radians(a)), 0.05, 0.075, 0.22, 0.08, "Stone_warm", yaw=a + 90, col=False)
    Rn.box(0, 0, 0.05, 0.08, 0.5, 0.08, "Stone_warm", col=False); Rn.box(0, 0, 0.05, 0.08, 0.08, 0.5, "Stone_warm", col=False)
    A[n].set_actor_location(unreal.Vector(x*100, y*100, (g + 0.1)*100), False, False)
A["LOC_ValleyGate"].set_actor_location(unreal.Vector(*[v*100 for v in kit.Frame(GX, GY, GZ, YAW, "", "").w(-6, 0)], (GZ + 0.1)*100), False, False)
# paving uses the ash stone (set in the level by the gmove job)
print("paving", nt, "saved", hv.save())

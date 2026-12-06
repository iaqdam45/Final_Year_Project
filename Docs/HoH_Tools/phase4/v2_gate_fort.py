import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
EAS = hv.EAS
for p in ("EastGate", "Fort_", "Footbridge_"): hv.clear(p)
acts = {a.get_actor_label(): a for a in EAS.get_all_level_actors()}
# ---- East gate: two stone towers, timber lintel, flat roof, open timber doors, short flanking walls
gx, gy, gyaw = 112, 118, 76.55
g0 = hv.ground(gx, gy)
f = kit.Frame(gx, gy, g0, gyaw, "Env/Village/EastGate", "EastGate")
for s in (-1, 1):
    f.box(s*5.0, 0, -1.0, 6.4, 2.6, 2.8, "StoneGrey")
    f.box(s*5.0, 0, 6.4, 6.7, 3.0, 3.2, "Mud")
    f.box(s*11.5, 0, -1.0, 3.0, 10.4, 0.8, "StoneGrey")                         # flanking village wall
    f.box(s*11.5, 0, 3.0, 3.15, 10.6, 1.0, "Mud", col=False)
    f.box(s*3.15, -1.9*s*0 + 1.6, 0.0, 4.2, 0.15, 3.3, "Timber", yaw=0)          # door leaves swung open
f.box(0, 0, 4.9, 5.5, 12.6, 0.7, "TimberDark")                                  # lintel beam
f.box(0, 0, 5.5, 5.85, 12.8, 3.4, "Mud")                                        # roof slab
for s in (-1, 1): f.box(0, s*1.6, 5.85, 6.2, 12.8, 0.2, "Mud")
for i in range(12): f.box(-5.5 + i, 0, 5.3, 5.48, 0.16, 3.8, "Timber", col=False)  # joist ends
# ---- Fort / watchtower landmark (TexturedFort kit) on the spur
fx, fy, fyaw, sc = -170, -92, 20, 0.45
fz = hv.ground(fx, fy) + 19.44 * sc - 1.0
for p in unreal.EditorAssetLibrary.list_assets("/Game/assets/TexturedFort", False, False):
    p = p.split(".")[0]
    if isinstance(unreal.load_asset(p), unreal.StaticMesh):
        hv.spawn(p, "Fort_" + p.split("/")[-1], "Env/Village/Fort", fx, fy, fz, yaw=fyaw, scale=(100*sc,)*3)
# ---- Footbridge: re-skin the blockout deck/rails as timber, add posts, towers and under-beams
d = acts["BO_Footbridge_Deck"]; L = d.get_actor_scale3d().x; dl = d.get_actor_location(); dr = d.get_actor_rotation()
for n in ("BO_Footbridge_Deck", "BO_Footbridge_Rail1", "BO_Footbridge_Rail2"):
    a = acts[n]; a.static_mesh_component.set_material(0, kit.M("Timber")); a.set_actor_label(n.replace("BO_", "")); a.set_folder_path("Env/Village/Footbridge")
cx, cy, cz = dl.x/100, dl.y/100, dl.z/100
fb = kit.Frame(cx, cy, cz, dr.yaw, "Env/Village/Footbridge", "Footbridge")
for i in range(int(L/4) + 1):
    t = -L/2 + i*L/int(L/4)
    for s in (-1, 1): fb.box(t, s*1.65, 0, 1.25, 0.18, 0.18, "TimberDark")
for t in (-L/2 - 1.0, L/2 + 1.0):
    for s in (-1, 1): fb.box(t, s*1.9, -3, 4.5, 0.35, 0.35, "TimberDark")
    fb.box(t, 0, 4.2, 4.5, 0.3, 4.2, "TimberDark")
for s in (-1, 1): fb.box(0, s*1.2, -0.65, -0.2, L, 0.3, "TimberDark", col=False)
print("gate z", round(g0, 1), "fort z", round(fz, 1), "bridge L", round(L, 1))
for n in [k for k in acts if k.startswith(("BO_EastGate", "BO_Fort"))]: EAS.destroy_actor(acts[n])
print("saved", hv.save())

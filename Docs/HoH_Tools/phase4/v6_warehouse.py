import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit
for m in (hv, kit): importlib.reload(m)
EAS = hv.EAS
hv.clear("Warehouse_"); hv.clear("WH_")
R = random.Random(42)
cx, cy, yaw = -228, 55, -48.81407483429035
f0 = kit.Frame(cx, cy, 0, yaw, "", "")
gs = [hv.ground(*f0.w(a*11, b*6)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
fl = max(gs) + 0.05
FD = "Env/Warehouse"
f = kit.Frame(cx, cy, fl, yaw, FD + "/Structure", "Warehouse")
hw, hd, t = 12.0, 7.0, 0.6
f.box(0, 0, min(gs) - fl - 1.2, 0.2, 2*hw + 0.6, 2*hd + 0.6, "StoneDark")            # plinth + floor
f.box(0, 0, 0.19, 0.21, 2*hw - 1.2, 2*hd - 1.2, "Timber", col=False)                 # plank floor skin
Z1, Z2 = 4.2, 7.6
def wall(axis, pos, a, b, ops_low, ops_up):
    fn = kit.wall_x if axis == "x" else kit.wall_y
    args = (a, b, pos) if axis == "x" else (pos, a, b)
    fn(f, *args, 0.2, Z1, t, "StoneGrey", ops_low)
    fn(f, *args, Z1, Z2, t*0.7, "Timber", ops_up)
    if axis == "x": f.box((a+b)/2, pos, Z1 - 0.15, Z1 + 0.05, b - a, t + 0.1, "TimberDark")
    else: f.box(pos, (a+b)/2, Z1 - 0.15, Z1 + 0.05, t + 0.1, b - a, "TimberDark")
hi = lambda c: (c, 0.9, 5.4, 6.4)
# Nx (main doors, SW end): 4 m doorway
wall("y", -hw + t/2, -hd, hd, [(0, 4.0, 0.2, 4.0)], [hi(-4), hi(4)])
f.box(-hw + t/2, 0, 4.0, 4.4, t + 0.2, 4.8, "TimberDark")                            # door lintel
wall("y", hw - t/2, -hd, hd, [], [hi(-3.5), hi(3.5)])                                # Px
wall("x", -hd + t/2, -hw + t, hw - t, [], [hi(-7), hi(0), hi(7)])                    # Ny
# Py faces the village: broken side wall = the way in (3.2 m breach near the door end, ragged top)
wall("x", hd - t/2, -hw + t, hw - t, [(-6.5, 3.2, 0.2, 4.2)], [hi(2), hi(8), (-6.5, 4.4, Z1, Z2)])
for dx, z in ((-8.6, 2.9), (-8.25, 3.5), (-4.35, 2.6), (-4.75, 3.3)):                 # ragged breach edges
    f.box(dx, hd - t/2, z - 0.5, z, 0.8, t, "StoneGrey", roll=R.uniform(-6, 6))
for i in range(9):                                                                   # rubble spill (walkable, low)
    f.box(-6.5 + R.uniform(-2.2, 2.2), hd + R.uniform(-1.6, 1.4), -0.1, R.uniform(0.15, 0.32), R.uniform(0.4, 0.9), R.uniform(0.4, 0.8), "StoneGrey", yaw=R.uniform(0, 90))
# interior posts + beams
for x in (-6, 0, 6):
    f.box(x, 0, 0.2, Z2, 0.45, 0.45, "TimberDark")
f.box(-3, 0, Z2 - 0.5, Z2, 18.5, 0.5, "TimberDark")                                  # ridge beam (partly broken, east end)
f.box(9.5, 0.4, Z2 - 2.2, Z2 - 1.7, 5.0, 0.5, "TimberDark", pitch=-24)               # snapped beam hanging down
# roof: mud slab panels on rafters, with two caved-in holes (light shafts)
holes = [(-4.5, -0.5), (3.5, 6.5)]
x = -hw
while x < hw - 0.01:
    x1 = x + 1.5; xm = (x + x1)/2
    inhole = any(a < xm < b for a, b in holes)
    if not inhole:
        f.box(xm, 0, Z2, Z2 + 0.35, 1.52, 2*hd + 0.4, "Mud")
        f.box(xm, 0, Z2 - 0.3, Z2, 0.25, 2*hd, "Timber", col=False)
    else:
        if R.random() < 0.5:                                                         # broken rafter hanging
            f.box(xm, R.uniform(-3, 3), Z2 - 2.6, Z2 - 0.1, 0.22, 0.22, "Timber", pitch=R.uniform(25, 60), roll=R.uniform(-20, 20), col=False)
    x = x1
for s in (-1, 1): f.box(0, s*(hd + 0.1), Z2 + 0.35, Z2 + 0.7, 2*hw + 0.4, 0.25, "Mud")
# collapsed roof debris on the floor under the holes
for (a, b) in holes:
    m = (a + b)/2
    f.box(m, -1.0, 0.2, 0.75, b - a + 0.5, 6.5, "Mud", roll=12, yaw=R.uniform(-10, 10))
    for i in range(4):
        f.box(m + R.uniform(-1.5, 1.5), R.uniform(-4, 3), 0.25, 0.5, 4.5, 0.25, "Timber", yaw=R.uniform(-60, 60), roll=R.uniform(-15, 15))
# main doors blocked: rubble bank + fallen beams in the doorway (no gap the capsule fits through)
d = kit.Frame(cx, cy, fl, yaw, FD + "/BlockedDoors", "Warehouse_DoorBlock")
d.box(-hw - 0.2, 0, 0.0, 1.55, 1.6, 4.4, "StoneDark", roll=4)
for z, rl in ((2.3, 28), (2.3, -28), (3.1, 3)):
    d.box(-hw - 0.5, 0, z - 0.25, z + 0.25, 0.5, 6.0, "TimberDark", roll=rl)
for i in range(6):
    d.box(-hw - 1.4 - R.uniform(0, 1.2), R.uniform(-2.2, 2.2), -0.1, R.uniform(0.3, 0.7), R.uniform(0.5, 1.0), R.uniform(0.5, 1.0), "StoneGrey", yaw=R.uniform(0, 90))
d.box(-hw - 1.0, 2.4, 0.2, 2.4, 0.18, 2.1, "Timber", yaw=15, roll=-70, col=False)      # broken door leaf
# interior props: smashed crates, torn grain sacks, tools, shelves, frost
p = kit.Frame(cx, cy, fl, yaw, FD + "/Props", "WH_Prop")
for x in (-9, -3, 3, 9):                                                             # shelves along Ny wall
    if -4.5 < x < -0.5 or 3.5 < x < 6.5: continue
    for z in (0.9, 1.8): p.box(x, -hd + 1.0, z, z + 0.08, 3.6, 0.7, "Timber")
    for s in (-1, 1): p.box(x + s*1.75, -hd + 1.0, 0.2, 2.0, 0.1, 0.7, "TimberDark")
crates = [(-9.5, 4.5), (-8.5, 5.2), (-9.2, 3.2), (8.5, 4.8), (9.6, 3.8), (8.8, -2.5), (-1.5, 4.8), (1.0, -4.8), (5.5, -1.0), (-7.5, -3.5)]
for i, (x, y) in enumerate(crates):
    if R.random() < 0.55:
        p.box(x, y, 0.2, 1.0, 0.85, 0.85, "Timber", yaw=R.uniform(-25, 25))
        if R.random() < 0.4: p.box(x + 0.1, y, 1.0, 1.7, 0.75, 0.75, "Timber", yaw=R.uniform(-25, 25))
    else:                                                                             # smashed: planks
        for k in range(5): p.box(x + R.uniform(-0.8, 0.8), y + R.uniform(-0.8, 0.8), 0.2, 0.27, 0.9, 0.18, "Timber", yaw=R.uniform(0, 180), roll=R.uniform(-12, 12), col=False)
SPH = "/Engine/BasicShapes/Sphere"
for i in range(12):                                                                    # grain sacks (some torn = flattened + grain spill)
    x, y = R.uniform(-10, 10), R.choice([R.uniform(-5.5, -4), R.uniform(3.5, 5.6)])
    if any(a < x < b for a, b in holes): continue
    torn = R.random() < 0.5
    p.mesh(SPH, x, y, 0.45 if not torn else 0.3, yaw=R.uniform(0, 180), scale=(0.75, 0.55, 0.8 if not torn else 0.4), mats=["Sack"], col=not torn)
    if torn: p.box(x + 0.6, y, 0.2, 0.24, 1.2, 0.8, "MudLight", yaw=R.uniform(0, 180), col=False)
CYL = "/Engine/BasicShapes/Cylinder"
for i in range(6):                                                                      # tools: handles + iron heads
    x, y, yw = R.uniform(-9, 9), R.uniform(-5, 5), R.uniform(0, 180)
    p.mesh(CYL, x, y, 0.24, yaw=yw, pitch=90, scale=(0.05, 0.05, 1.3), mats=["Timber"], col=False)
    p.box(x, y, 0.2, 0.3, 0.3, 0.12, "StoneDark", yaw=yw, col=False)
SN = "/Game/MWLandscapeAutoMaterial/Meshes/Cover/SM_MWAM_Snow"
for (x, y) in ((-2.5, -1), (5, 0.5), (-5.8, 4.8), (-10.5, -5.5), (10.5, -5.5), (2, 5.5)):  # frost / blown snow
    p.mesh(SN, x, y, 0.12, yaw=R.uniform(0, 360), scale=(R.uniform(12, 20), R.uniform(10, 16), 1.2), col=False)
# lights: shafts through the roof holes + a dim fill
L = kit.Frame(cx, cy, fl, yaw, FD + "/Lights", "WH_Light")
for i, (a, b) in enumerate(holes):
    wx, wy = L.w((a + b)/2, 0)
    sl = EAS.spawn_actor_from_class(unreal.SpotLight, unreal.Vector(wx*100, wy*100, (fl + Z2 + 2.5)*100), unreal.Rotator(roll=0, pitch=-80, yaw=yaw + 90))
    sl.set_actor_label("WH_Light_Shaft_%d" % i); sl.set_folder_path(FD + "/Lights")
    c = sl.spot_light_component
    c.set_editor_property("intensity", 60.0); c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS)
    c.set_editor_property("light_color", unreal.Color(255, 236, 205, 255)); c.set_editor_property("outer_cone_angle", 24.0); c.set_editor_property("inner_cone_angle", 12.0)
    c.set_editor_property("attenuation_radius", 1400.0); c.set_editor_property("volumetric_scattering_intensity", 6.0)
wx, wy = L.w(0, 0)
pl = EAS.spawn_actor_from_class(unreal.PointLight, unreal.Vector(wx*100, wy*100, (fl + 3.5)*100), unreal.Rotator())
pl.set_actor_label("WH_Light_Fill"); pl.set_folder_path(FD + "/Lights")
pc = pl.point_light_component
pc.set_editor_property("intensity", 4.0); pc.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS)
pc.set_editor_property("light_color", unreal.Color(190, 205, 235, 255)); pc.set_editor_property("attenuation_radius", 1300.0); pc.set_editor_property("cast_shadows", False)
# local fog so the shafts read
try:
    lf = EAS.spawn_actor_from_class(unreal.LocalFogVolume, unreal.Vector(cx*100, cy*100, (fl + 4)*100), unreal.Rotator(0, yaw, 0) if False else unreal.Rotator(roll=0, pitch=0, yaw=yaw))
    lf.set_actor_label("WH_LocalFog"); lf.set_folder_path(FD + "/Lights"); lf.set_actor_scale3d(unreal.Vector(11/2.56, 6/2.56, 3.8/2.56)); lc = lf.get_component_by_class(unreal.LocalFogVolumeComponent); lc.set_editor_property("radial_fog_extinction", 0.25); lc.set_editor_property("height_fog_extinction", 0.0)
except Exception as e: print("fog", e)
for a in EAS.get_all_level_actors():
    if a.get_actor_label().startswith("BO_Warehouse_"): EAS.destroy_actor(a)
print("floor", round(fl, 2), "breach outside", [round(v, 1) for v in f.w(-6.5, hd + 2.5)], "inside", [round(v, 1) for v in f.w(-6.5, 3)], "door", [round(v, 1) for v in f.w(-hw - 2.5, 0)])
print("saved", hv.save())

import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS; EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary
# ---- window glow material
WG = "/Game/HunzaValley/Materials/FX/M_HV_WindowGlow"
if not EAL.does_asset_exist(WG):
    m = unreal.AssetToolsHelpers.get_asset_tools().create_asset("M_HV_WindowGlow", "/Game/HunzaValley/Materials/FX", unreal.Material, unreal.MaterialFactoryNew())
    m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    c = MEL.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, 0); c.set_editor_property("constant", unreal.LinearColor(1.0, 0.45, 0.12, 1))
    s = MEL.create_material_expression(m, unreal.MaterialExpressionScalarParameter, -300, 150); s.set_editor_property("parameter_name", "Glow"); s.set_editor_property("default_value", 6.0)
    mu = MEL.create_material_expression(m, unreal.MaterialExpressionMultiply, -100, 0)
    MEL.connect_material_expressions(c, "", mu, "A"); MEL.connect_material_expressions(s, "", mu, "B")
    MEL.connect_material_property(mu, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR); MEL.recompile_material(m); EAL.save_asset(WG)
hv.clear("Hut_"); hv.clear("BO_BabaHut")
KD = "/Game/HunzaValley/Materials/Kit/"
for n in ("StoneDark", "StoneGrey", "StoneWarm", "Timber", "TimberDark", "Sack", "Thatch", "MudLight", "Apricot"):
    dst = KD + "MI_HV_Kit_%s_Int" % n
    if not EAL.does_asset_exist(dst): EAL.duplicate_asset(KD + "MI_HV_Kit_" + n, dst)
    mi = unreal.load_asset(dst); MEL.set_material_instance_scalar_parameter_value(mi, "SnowStrength", -2.0); MEL.update_material_instance(mi); EAL.save_asset(dst)
INT = {"Stone_dark": "StoneDark_Int", "Stone_grey": "StoneGrey_Int", "Stone_warm": "StoneWarm_Int", "Stone_ochre": "StoneWarm_Int", "Timber_old": "Timber_Int",
       "Timber_dark": "TimberDark_Int", "MudLight": "MudLight_Int", "Apricot": "Apricot_Int", "Sack": "Sack_Int", "Thatch": "Thatch_Int"}
class IFrame(kit.Frame):
    def box(s, lx, ly, z0, z1, sx, sy, mat, **k): return kit.Frame.box(s, lx, ly, z0, z1, sx, sy, INT.get(mat, mat), **k)
R = random.Random(3)
CX, CY, YAW = -384.0, -124.0, 129.0
W, D, H, T = 8.0, 10.0, 3.0, 0.5; hw, hd = W/2, D/2
f0 = kit.Frame(CX, CY, 0, YAW, "", "")
gs = [hv.ground(*f0.w(x, y)) for x in (-hw, 0, hw) for y in (-hd, 0, hd)]
FF = max(gs) + 0.2
print("ground min/max", round(min(gs), 2), round(max(gs), 2), "floor", round(FF, 2))
F = kit.Frame(CX, CY, FF, YAW, "Env/Hut/Building", "Hut_B")
FW = "Stone_warm"
F.box(0, 0, min(gs) - FF - 1.0, 0, W + 0.4, D + 0.4, "Stone_dark")                                        # plinth / floor
F.box(0, 0, -0.02, 0.02, W - 2*T, D - 2*T, "TimberDark_Int", col=False)                                      # plank floor
kit.wall_x(F, -hw, hw, -(hd - T/2), 0, H, T, FW, [(0, 1.4, 0, 2.3), (-2.3, 0.8, 1.1, 1.9), (2.3, 0.8, 1.1, 1.9)])   # front: door + 2 windows
kit.wall_x(F, -hw, hw, (hd - T/2), 0, H, T, FW)                                                           # back = carving wall (blank)
kit.wall_y(F, -(hw - T/2), -hd + T, hd - T, 0, H, T, FW, [(-3.0, 0.8, 1.1, 1.9)])                         # west wall: one window
kit.wall_y(F, (hw - T/2), -hd + T, hd - T, 0, H, T, FW, [(-2.6, 0.8, 1.1, 1.9)])                          # east wall: window + fireplace
for lx, ly, w, ax in ((0, -(hd - T/2), 1.4, "x"), (-2.3, -(hd - T/2), 0.8, "x"), (2.3, -(hd - T/2), 0.8, "x")):  # timber lintels
    F.box(lx, ly - 0.03, 2.3 if w > 1 else 1.9, (2.3 if w > 1 else 1.9) + 0.18, w + 0.5, T + 0.08, "Timber_old")
for lx, ly in ((-(hw - T/2), -3.0), ((hw - T/2), -2.6)): F.box(lx, ly, 1.9, 2.08, T + 0.08, 1.3, "Timber_old")
# roof
F.box(0, 0, H, H + 0.3, W + 0.4, D + 0.4, "Plaster_weathered")
for sx in (-1, 1): F.box(sx*(hw + 0.1), 0, H + 0.3, H + 0.55, 0.2, D + 0.4, "Plaster_weathered")
for sy in (-1, 1): F.box(0, sy*(hd + 0.1), H + 0.3, H + 0.55, W + 0.4, 0.2, "Plaster_weathered")
for i in range(9):
    x = -hw + 0.45 + i*(W - 0.9)/8
    for sy in (-1, 1): F.box(x, sy*(hd + 0.25), H - 0.12, H + 0.05, 0.16, 0.5, "Timber_old", col=False)
for i in range(5): F.box(-hw + T + 0.6 + i*(W - 2*T - 1.2)/4, 0, H - 0.25, H, 0.22, D - 2*T, "TimberDark_Int", col=False)   # ceiling beams
F.box(0, -hd - 0.35, -0.3, 0.0, 2.0, 0.7, "Stone_dark")                                                   # doorstep
# door leaf swung open
F.box(-0.7 - 0.04, -hd + T + 0.45, 0.02, 2.25, 0.08, 0.9, "Timber_dark", yaw=0)
# window glow panes (single-sided planes facing out) + lantern-ish outside glow
plane = unreal.load_asset("/Engine/BasicShapes/Plane"); glow = unreal.load_asset(WG)
def pane(lx, ly, nx, ny, w):
    wx, wy = F.w(lx, ly); a = EAS.spawn_actor_from_object(plane, unreal.Vector(wx*100, wy*100, (FF + 1.5)*100), unreal.Rotator())
    fyaw = YAW + math.degrees(math.atan2(ny, nx))
    a.set_actor_rotation(unreal.Rotator(roll=0, pitch=-90, yaw=fyaw), False)   # plane normal +Z -> rotated to +X (outward)
    a.set_actor_scale3d(unreal.Vector(0.8/1.0, w/1.0, 1)); a.set_actor_label("Hut_Window_%d" % len(panes)); a.set_folder_path("Env/Hut/Building")
    c = a.static_mesh_component; c.set_material(0, glow); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); c.set_editor_property("cast_shadow", False); panes.append(a)
panes = []
pane(-2.3, -(hd - 0.15), 0, -1, 0.8); pane(2.3, -(hd - 0.15), 0, -1, 0.8); pane(-(hw - 0.15), -3.0, -1, 0, 0.8); pane((hw - 0.15), -2.6, 1, 0, 0.8)
# ---- fireplace on the east wall (inner face lx = hw - T)
I = IFrame(CX, CY, FF, YAW, "Env/Hut/Interior", "Hut_I")
ix = hw - T; fy = 1.6
I.box(ix - 0.45, fy, 0, 0.25, 1.1, 2.0, "Stone_dark")                       # hearth slab
I.box(ix - 0.1, fy, 0.25, 1.3, 0.2, 1.4, "Stone_dark")                      # firebox back
for s in (-1, 1): I.box(ix - 0.4, fy + s*0.8, 0, 1.3, 0.6, 0.25, "Stone_grey")   # jambs
I.box(ix - 0.42, fy, 1.3, 1.55, 0.75, 1.95, "Stone_grey")                    # lintel
I.box(ix - 0.5, fy, 1.55, 1.62, 0.6, 2.2, "Timber_old")                      # mantel shelf
I.box(ix - 0.3, fy, 1.62, H, 0.6, 1.3, "Stone_grey")                        # chimney breast
for k in range(3): I.box(ix - 0.45, fy + R.uniform(-0.25, 0.25), 0.3 + k*0.07, 0.36 + k*0.07, 0.07, 0.55, "Timber_old", yaw=R.uniform(-40, 40), col=False)
kit.fire(I, ix - 0.45, fy, 0.28, 0.55, intensity=140.0, radius=1100.0, label="Fireplace")
# chimney stack outside
O = kit.Frame(CX, CY, FF, YAW, "Env/Hut/Building", "Hut_B")
O.box(hw + 0.45, fy, min(gs) - FF - 0.3, H + 1.6, 0.9, 1.4, "Stone_warm"); O.box(hw + 0.45, fy, H + 1.6, H + 1.75, 1.1, 1.6, "Stone_dark")
for k in range(2):                                                          # mantel jars
    I.mesh("/Game/assets/pot_food/pot/ceramic_pot_4k", ix - 0.5, fy - 0.6 + k*1.1, 1.62, yaw=R.uniform(0, 360), scale=(0.45,)*3, col=False, label="Hut_MantelJar%d" % k)
# ---- shelves with jars on the west wall (inner face lx = -hw + T), ly 0..2.8
sx = -hw + T + 0.2
for k, z in enumerate((0.9, 1.4, 1.9)):
    I.box(sx, 1.4, z - 0.04, z, 0.38, 2.6, "Timber_old")
    for j in range(R.randint(4, 6)):
        ly = 0.3 + j*0.45 + R.uniform(-0.05, 0.05); r = R.random()
        if r < 0.45: I.mesh("/Game/assets/pot_food/pot/ceramic_pot_4k", sx, ly, z, yaw=R.uniform(0, 360), scale=(R.uniform(0.3, 0.42),)*3, col=False, label="Hut_Jar_%d_%d" % (k, j))
        elif r < 0.8:
            d = R.uniform(0.14, 0.22); I.cyl(sx, ly, z, z + R.uniform(0.2, 0.34), d, R.choice(["MudLight", "Stone_ochre", "Apricot"]), col=False)
        else: I.mesh("/Game/assets/pot_food/apricot/apricot_01_fbx/StaticMeshes/apricot_01_fbx", sx, ly, z + 0.03, scale=(1.0,)*3, col=False, label="Hut_Apricot_%d_%d" % (k, j))
for ly in (0.12, 2.68):
    I.box(sx, ly, 0, 2.0, 0.38, 0.06, "Timber_old")                       # shelf uprights
# ---- hanging herbs from a pole
pole = I.cyl(0, -1.6, H - 0.55, H - 0.5, 0.06, "Timber_old", col=False)
pole.set_actor_rotation(unreal.Rotator(roll=0, pitch=90, yaw=YAW), False); pole.set_actor_scale3d(unreal.Vector(0.06, 0.06, 4.0))
for k in range(9):
    lx = -1.8 + k*0.45 + R.uniform(-0.08, 0.08); L = R.uniform(0.35, 0.5); mat = R.choice(["Thatch", "Thatch", "Sack"])
    I.box(lx, -1.6, H - 0.68, H - 0.53, 0.008, 0.008, "Timber_old", col=False)                          # twine
    I.box(lx, -1.6, H - 0.72, H - 0.66, 0.06, 0.06, "Timber_old", col=False)                            # tie
    for j in range(6):
        I.box(lx + R.uniform(-0.03, 0.03), -1.6 + R.uniform(-0.03, 0.03), H - 0.68 - L, H - 0.68, 0.025, 0.025, mat,
              pitch=R.uniform(-9, 9), roll=R.uniform(-9, 9), col=False)
# ---- rugs, cushions, low table, sleeping mat
def rug(lx, ly, sx_, sy_, mat, yaw=0, n=0):
    wx, wy = I.w(lx, ly); a = EAS.spawn_actor_from_object(plane, unreal.Vector(wx*100, wy*100, (FF + 0.025 + n*0.004)*100), unreal.Rotator(yaw=YAW + yaw))
    a.set_actor_scale3d(unreal.Vector(sx_, sy_, 1)); a.set_actor_label("Hut_Rug%d" % n); a.set_folder_path("Env/Hut/Interior")
    c = a.static_mesh_component; c.set_material(0, unreal.load_asset(mat)); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
rug(0.6, 0.3, 3.0, 2.2, "/Game/assets/BABAROSHAN/Earthy_Geometric_Embroidered_Wool_Pattern_Mat", 0, 0)
rug(2.2, 1.6, 1.4, 2.4, "/Game/Animations/STAFFSMASH/Carpet_fabric_001", 0, 1)
rug(-2.4, -2.6, 1.0, 2.2, "/Game/Animations/STAFFSMASH/Carpet_fabric_001", 0, 2)
CUSH = ["/Game/assets/BABAROSHAN/Earthy_Geometric_Embroidered_Wool_Pattern_Mat", "/Game/Animations/STAFFSMASH/Carpet_fabric_001", "Sack"]
for k, (lx, ly) in enumerate(((-0.9, 0.3), (2.1, 0.3), (0.6, -0.9), (0.6, 1.5), (-0.9, 1.2))):
    I.box(lx, ly, 0.03, 0.2, 0.65, 0.65, CUSH[k % 3], yaw=R.uniform(-15, 15), col=False)
I.box(0.6, 0.3, 0.0, 0.35, 1.1, 0.7, "Timber_old")                         # low table
I.mesh("/Game/assets/pot_food/pot/ceramic_pot_4k", 0.4, 0.3, 0.35, yaw=30, scale=(0.5,)*3, col=False, label="Hut_TablePot")
I.mesh("/Game/assets/pot_food/bread/Bread-Bakery/ryebread/Meshes/SM_ryebread_LOD0", 0.85, 0.35, 0.35, yaw=70, scale=(1.0,)*3, col=False, label="Hut_Bread")
I.box(-2.4, -2.6, 0.03, 0.25, 0.9, 2.0, "Sack", col=False)                 # sleeping mat
I.box(-2.4, -3.45, 0.25, 0.42, 0.8, 0.35, "Sack", col=False)               # pillow
I.box(-2.6, 3.3, 0.0, 0.9, 0.5, 0.5, "Timber_dark")                        # storage chest in corner (away from carving wall centre)
# fill light (dim, warm) so the carving wall reads
pl = EAS.spawn_actor_from_class(unreal.PointLight, unreal.Vector(*[v*100 for v in I.w(0, 2.0)], (FF + 2.4)*100), unreal.Rotator())
pl.set_actor_label("Hut_FillLight"); pl.set_folder_path("Env/Hut/Interior"); c = pl.point_light_component
c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_editor_property("intensity", 22.0)
c.set_editor_property("light_color", unreal.Color(255, 170, 110, 255)); c.set_editor_property("attenuation_radius", 650.0); c.set_editor_property("cast_shadows", False)
# ---- exterior dressing: woodpile + bench
X = kit.Frame(CX, CY, FF, YAW, "Env/Hut/Exterior", "Hut_X")
for k in range(4):
    wx, wy = X.w(-hw - 0.6, -2.0 + k*0.05); g = hv.gmin(wx, wy, 0.5)
    hv.spawn("/Game/assets/nature/trunk/dead_tree_trunk_02_4k", "Hut_X_Wood%d" % k, X.folder, wx, wy, g + 0.1 + k*0.2, yaw=YAW + 90, scale=(0.3, 0.22, 0.22), collide=(k == 0))
# ---- markers
loc = {a.get_actor_label(): a for a in EAS.get_all_level_actors() if a.get_actor_label().startswith("LOC_Hut") or a.get_actor_label() == "LOC_BabaHut"}
def setloc(n, lx, ly, z):
    wx, wy = I.w(lx, ly); loc[n].set_actor_location(unreal.Vector(wx*100, wy*100, z*100), False, False)
setloc("LOC_HutInterior", 0.6, -2.0, FF + 0.1)
setloc("LOC_HutCarvingWall", 0, hd - T - 0.6, FF + 0.1)
wx, wy = I.w(0, -hd - 2.5); loc["LOC_BabaHut"].set_actor_location(unreal.Vector(wx*100, wy*100, (hv.ground(wx, wy) + 0.1)*100), False, False)
# ---- descent path cairns
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))
pts = L["paths"]["descent"]; acc = 0; nc = 0; mx = 0
B = wild.mesh_by("boulder_01_4k")
for a, b in zip(pts, pts[1:]):
    n = int(math.dist(a, b)); ux, uy = (b[0]-a[0])/n, (b[1]-a[1])/n
    for i in range(n):
        x, y = a[0] + ux*i, a[1] + uy*i; acc += 1
        s = math.degrees(math.atan(abs(hv.ground(x + ux, y + uy) - hv.ground(x, y)))); mx = max(mx, s)
        if acc % 40 == 20:
            cx, cy = x - uy*2.8, y + ux*2.8; z = hv.gmin(cx, cy, 0.5) - 0.15
            for k, sc in enumerate((0.7, 0.55, 0.4, 0.28)):
                hv.spawn(B, "Hut_DescentCairn%d_%d" % (nc, k), "Env/Hut/Descent", cx, cy, z, yaw=R.uniform(0, 360), scale=(sc, sc*0.8, sc*0.8), collide=(k == 0)); z += 0.85*sc
            nc += 1
print("descent cairns", nc, "max slope along descent %.1f deg" % mx)
lx, ly = pts[1]; loc["LOC_HutDescent"].set_actor_location(unreal.Vector(lx*100, ly*100, (hv.ground(lx, ly) + 0.1)*100), False, False)
print("door ground", round(hv.ground(*I.w(0, -hd - 0.8)), 2), "floor", round(FF, 2))
print("saved", hv.save())

# Hunza kitbash helpers: boxes in a local frame (metres) -> StaticMeshActors
import unreal, math, random
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
CUBE = unreal.load_asset("/Engine/BasicShapes/Cube"); CYL = unreal.load_asset("/Engine/BasicShapes/Cylinder")
MD = "/Game/HunzaEnv/Materials/"
_mc = {}
KD = "/Game/HunzaValley/Materials/Kit/"
ALIAS = {"Stone_warm": "StoneWarm", "Stone_grey": "StoneGrey", "Stone_ochre": "StoneWarm", "Stone_dark": "StoneDark",
         "Plaster_weathered": "Mud", "Plaster_ivory": "MudLight", "Timber_old": "Timber", "Timber_dark": "TimberDark", "Timber_honey": "Timber"}
def M(n):
    if n not in _mc:
        n2 = ALIAS.get(n, n)
        _mc[n] = unreal.load_asset(n2) if "/" in n2 else (unreal.load_asset(KD + "MI_HV_Kit_" + n2) or unreal.load_asset(MD + "MI_Hunza_Fort_" + n2))

    return _mc[n]
class Frame:
    def __init__(s, x, y, z, yaw, folder, prefix):
        s.x, s.y, s.z, s.yaw, s.folder, s.prefix, s.n = x, y, z, yaw, folder, prefix, 0
    def w(s, lx, ly):
        r = math.radians(s.yaw); return s.x + lx*math.cos(r) - ly*math.sin(r), s.y + lx*math.sin(r) + ly*math.cos(r)
    def box(s, lx, ly, z0, z1, sx, sy, mat, yaw=0, pitch=0, roll=0, mesh=None, col=True, tag=""):
        """box centred lx,ly; vertical extent z0..z1 relative to frame z"""
        wx, wy = s.w(lx, ly); h = z1 - z0
        a = EAS.spawn_actor_from_object(mesh or CUBE, unreal.Vector(wx*100, wy*100, (s.z + (z0+z1)/2)*100 - (0 if mesh is None else 0)),
                                        unreal.Rotator(roll=roll, pitch=pitch, yaw=s.yaw + yaw))
        a.set_actor_scale3d(unreal.Vector(sx, sy, h))
        s.n += 1; a.set_actor_label("%s_%s%03d" % (s.prefix, tag, s.n)); a.set_folder_path(s.folder)
        c = a.static_mesh_component; c.set_material(0, M(mat))
        if not col: c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        c.set_editor_property("mobility", unreal.ComponentMobility.STATIC)
        return a
    def cyl(s, lx, ly, z0, z1, d, mat, pitch=0, yaw=0, roll=0, col=True):
        return s.box(lx, ly, z0, z1, d, d, mat, yaw=yaw, pitch=pitch, roll=roll, mesh=CYL, col=col, tag="c")
    def mesh(s, path, lx, ly, lz, yaw=0, scale=(1,1,1), mats=None, col=True, pitch=0, roll=0, label=None):
        wx, wy = s.w(lx, ly)
        a = EAS.spawn_actor_from_object(unreal.load_asset(path), unreal.Vector(wx*100, wy*100, (s.z+lz)*100), unreal.Rotator(roll=roll, pitch=pitch, yaw=s.yaw+yaw))
        a.set_actor_scale3d(unreal.Vector(*scale)); s.n += 1
        a.set_actor_label(label or "%s_m%03d" % (s.prefix, s.n)); a.set_folder_path(s.folder)
        if mats:
            for i, m in enumerate(mats):
                if m: a.static_mesh_component.set_material(i, M(m))
        if not col: a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        return a

def wall_x(f, x0, x1, ly, z0, z1, t, mat, openings=()):
    """wall along local x from x0..x1 at ly; openings = [(cx, w, zb, zt)] cut out (doors/windows/breaches)"""
    cuts = sorted(openings)
    xs = x0
    for cx, w, zb, zt in cuts:
        a, b = cx - w/2, cx + w/2
        if a > xs: f.box((xs+a)/2, ly, z0, z1, a-xs, t, mat)
        if zb > z0: f.box(cx, ly, z0, zb, w, t, mat)
        if zt < z1: f.box(cx, ly, zt, z1, w, t, mat)
        xs = b
    if x1 > xs: f.box((xs+x1)/2, ly, z0, z1, x1-xs, t, mat)
def wall_y(f, lx, y0, y1, z0, z1, t, mat, openings=()):
    cuts = sorted(openings); ys = y0
    for cy, w, zb, zt in cuts:
        a, b = cy - w/2, cy + w/2
        if a > ys: f.box(lx, (ys+a)/2, z0, z1, t, a-ys, mat)
        if zb > z0: f.box(lx, cy, z0, zb, t, w, mat)
        if zt < z1: f.box(lx, cy, zt, z1, t, w, mat)
        ys = b
    if y1 > ys: f.box(lx, (ys+y1)/2, z0, z1, t, y1-ys, mat)

def house(f, w, d, storeys=1, wall="Stone_warm", upper="Plaster_weathered", roof="Plaster_weathered", door_x=0.0,
          door_side=-1, seed=0, lantern=True, balcony=False, apricots=False, base=-3.0, broken=0):
    """Hunza flat-roof house. Frame origin = floor level at footprint centre; front = local -y (door_side -1).
    broken: 0 intact, 1 = roof partly collapsed + one corner wall down"""
    R = random.Random(seed); t = 0.5; H1 = 3.3; hw, hd = w/2, d/2
    ff = 0.2  # floor top
    f.box(0, 0, base, ff, w + 0.5, d + 0.5, "Stone_dark")                       # plinth / foundation
    tops = []
    for s in range(storeys):
        z0 = ff + s*H1; z1 = z0 + H1; mat = wall if s == 0 else upper
        if broken and s == storeys-1: z1c = z0 + H1*0.55
        else: z1c = z1
        dw = (door_x, 1.8, z0, z0 + 2.5) if s == 0 else None
        wins = [(c, 0.8, z0+1.2, z0+2.0) for c in (-hw*0.55, hw*0.55) if abs(c-door_x) > 1.6]
        fy = door_side*(hd - t/2)
        wall_x(f, -hw, hw, fy, z0, z1, t, mat, ([dw] if dw else []) + wins)
        wall_x(f, -hw, hw, -fy, z0, z1c, t, mat, [(0, 0.7, z0+1.3, z0+1.9)])
        wall_y(f, -(hw - t/2), -hd+t, hd-t, z0, z1, t, mat, [(0, 0.7, z0+1.3, z0+1.9)])
        if broken and s == storeys-1:
            wall_y(f, (hw - t/2), -hd+t, 0, z0, z1, t, mat); wall_y(f, (hw - t/2), 0, hd-t, z0, z0+1.0, t, mat)
        else:
            wall_y(f, (hw - t/2), -hd+t, hd-t, z0, z1, t, mat)
        for c in [x for x in wins] + ([dw] if dw else []):                      # timber lintels + dark window backs
            f.box(c[0], fy + door_side*0.04, c[3], c[3]+0.18, c[1]+0.5, t+0.1, "Timber_old")
        for c in wins:
            f.box(c[0], fy - door_side*0.05, c[2], c[3], c[1], t*0.6, "Window_shadow", col=False)
        f.box(0, 0, z1-0.16, z1, w+0.06, d+0.06, "Timber_dark", col=False) if not broken else None  # timber band
        tops.append(z1)
    top = tops[-1]
    if not broken:
        f.box(0, 0, top, top+0.3, w+0.4, d+0.4, roof)                          # mud roof slab
        for sx in (-1, 1):                                                     # parapet
            f.box(sx*(hw+0.1), 0, top+0.3, top+0.6, 0.2, d+0.4, roof)
        for sy in (-1, 1):
            f.box(0, sy*(hd+0.1), top+0.3, top+0.6, w+0.4, 0.2, roof)
        n = int(w/0.9)
        for i in range(n):                                                     # protruding joist ends
            x = -hw + 0.45 + i*(w-0.9)/max(n-1, 1)
            for sy in (-1, 1): f.box(x, sy*(hd+0.25), top-0.12, top+0.05, 0.16, 0.5, "Timber_old", col=False)
        if lantern:
            lx, ly = R.uniform(-hw*0.3, hw*0.3), R.uniform(-hd*0.2, hd*0.2)
            f.box(lx, ly, top+0.3, top+0.9, 1.3, 1.3, "Timber_honey"); f.box(lx, ly, top+0.9, top+1.05, 1.7, 1.7, roof)
        if apricots:
            for i in range(R.randint(2, 3)):
                f.box(R.uniform(-hw*0.45, hw*0.45), R.uniform(-hd*0.5, hd*0.5), top+0.3, top+0.37, 1.8, 1.1, "Apricot", col=False, yaw=R.uniform(-20, 20))
    else:
        # collapsed roof: tilted slab pieces + beams on the floor
        f.box(-hw*0.35, 0, top-0.4, top-0.1, w*0.6, d*0.9, roof, pitch=0, roll=14)
        f.box(hw*0.3, hd*0.2, ff+0.6, ff+0.95, w*0.5, d*0.5, roof, roll=-25, yaw=8)
        for i in range(3):
            f.box(R.uniform(-hw*0.3, hw*0.5), R.uniform(-hd*0.5, hd*0.5), ff+0.3, ff+0.55, w*0.9, 0.22, "Timber_old", yaw=R.uniform(-30, 30), roll=R.uniform(-15, 15))
    if balcony and storeys > 1:
        z = ff + H1
        f.box(0, -door_side*0 + door_side*(hd+0.8), z-0.15, z, w*0.6, 1.6, "Timber_honey")
        f.box(0, door_side*(hd+1.55), z, z+1.0, w*0.6, 0.1, "Balcony_red_cedar", col=True)
        for sx in (-1, 1): f.box(sx*w*0.3, door_side*(hd+1.55), z-2.0, z, 0.2, 0.2, "Timber_dark")
    return top

def fire(f, lx, ly, z, size=1.0, light=True, intensity=40.0, radius=900.0, label="Fire"):
    """flame cards + flickering warm point light at local (lx,ly), height z above frame"""
    mat = unreal.load_asset("/Game/HunzaValley/Materials/FX/M_HV_Fire"); plane = unreal.load_asset("/Engine/BasicShapes/Plane")
    wx, wy = f.w(lx, ly); out = []
    for k, yaw in enumerate((0, 60, 120)):
        a = EAS.spawn_actor_from_object(plane, unreal.Vector(wx*100, wy*100, (f.z + z + 0.45*size)*100), unreal.Rotator(roll=90, pitch=0, yaw=f.yaw + yaw))
        a.set_actor_scale3d(unreal.Vector(0.75*size, 0.95*size, 1)); a.set_actor_label("%s_%s_Flame%d" % (f.prefix, label, k)); a.set_folder_path(f.folder)
        c = a.static_mesh_component; c.set_material(0, mat); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); c.set_editor_property("cast_shadow", False)
        out.append(a)
    if light:
        pl = EAS.spawn_actor_from_class(unreal.PointLight, unreal.Vector(wx*100, wy*100, (f.z + z + 0.6*size)*100), unreal.Rotator())
        pl.set_actor_label("%s_%s_Light" % (f.prefix, label)); pl.set_folder_path(f.folder)
        c = pl.point_light_component
        c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_editor_property("intensity", intensity)
        c.set_editor_property("light_color", unreal.Color(255, 150, 70, 255)); c.set_editor_property("attenuation_radius", radius)
        c.set_editor_property("source_radius", 15.0)
        c.set_editor_property("light_function_material", unreal.load_asset("/Game/HunzaValley/Materials/FX/M_HV_FireFlicker"))
        out.append(pl)
    return out

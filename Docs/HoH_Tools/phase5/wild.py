# shared helpers for Phase 5
import unreal, math, random
import hv, kit
AR = unreal.AssetRegistryHelpers.get_asset_registry()
_mp = {}
def mesh_by(name):
    if name.startswith("/"): return name
    if name not in _mp:
        for a in AR.get_assets(unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "StaticMesh")], package_paths=["/Game/Fab", "/Game/assets/nature"], recursive_paths=True)):
            if str(a.asset_name) == name: _mp[name] = str(a.package_name); break
    return _mp.get(name)
RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"
ROCKS = [(RK + "yickafjr", "MI_Hunza_Rock_yickafjr"), (RK + "yh4ncfz", "MI_Hunza_Rock_yh4ncfz"), (RK + "yidvbd0", "MI_Hunza_Rock_yidvbd0"),
         (RK + "yh4kdib", "MI_Hunza_Rock_yh4kdib"), ("boulder_01_4k", None), ("namaqualand_boulder_02_4k", None)]
def rock(R, label, folder, x, y, s, sink=0.3, mat=None, which=None, col=True, z=None, tilt=15):
    nm, mi = ROCKS[which] if which is not None else R.choice(ROCKS)
    mats = [mat] if mat else (["/Game/HunzaEnv/Materials/" + mi] if mi else None)
    return hv.spawn(mesh_by(nm), label, folder, x, y, (hv.ground(x, y) if z is None else z) - sink*s, yaw=R.uniform(0, 360),
                    pitch=R.uniform(-tilt, tilt), roll=R.uniform(-tilt, tilt), scale=(s, s, s*R.uniform(0.7, 1.1)), mats=mats, collide=col)
def blocker(label, folder, x0, y0, x1, y1, h=4.0, t=1.0):
    """invisible collision wall between two ground points"""
    L = math.hypot(x1-x0, y1-y0); cx, cy = (x0+x1)/2, (y0+y1)/2; yaw = math.degrees(math.atan2(y1-y0, x1-x0))
    g = min(hv.ground(x0, y0), hv.ground(x1, y1), hv.ground(cx, cy))
    a = hv.spawn("/Engine/BasicShapes/Cube", label, folder, cx, cy, g + h/2 - 1.0, yaw=yaw, scale=(L/1.0, t, h + 2.0))
    a.set_actor_scale3d(unreal.Vector(L, t, h + 2.0)); c = a.static_mesh_component
    c.set_visibility(False); a.set_actor_hidden_in_game(True); c.set_editor_property("cast_shadow", False)
    return a
def slope(x, y):
    gx = hv.ground(x+1, y) - hv.ground(x-1, y); gy = hv.ground(x, y+1) - hv.ground(x, y-1)
    return math.degrees(math.atan(math.hypot(gx, gy)/2))
def tree_mats(mesh_path, prefix_map):
    m = unreal.load_asset(mesh_path); out = []
    for s in m.static_materials:
        sn = str(s.material_slot_name); out.append(prefix_map.get(sn))
    return out
def find_mi(name, root="/Game"):
    for a in AR.get_assets(unreal.ARFilter(package_paths=[root], recursive_paths=True)):
        if str(a.asset_name) == name: return str(a.package_name)

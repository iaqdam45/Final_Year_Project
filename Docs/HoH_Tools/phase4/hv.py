import unreal, math
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
EAL = unreal.EditorAssetLibrary
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
import builtins
def _lcomps():
    c = getattr(builtins, "_hv_lc", None)
    if not c:
        c = []
        for a in EAS.get_all_level_actors():
            if isinstance(a, unreal.LandscapeProxy):
                ks = list(a.get_components_by_class(unreal.LandscapeHeightfieldCollisionComponent))
                xs = sorted(set(round(k.get_world_location().x) for k in ks)); step = (xs[1] - xs[0]) / 100.0
                for k in ks:
                    o = k.get_world_location()
                    c.append((o.x/100, o.x/100 + step, o.y/100, o.y/100 + step, k))
        builtins._hv_lc = c
    return c
def ground(x, y):
    """landscape height (m) at x,y (m), ignoring every other actor"""
    for x0, x1, y0, y1, k in _lcomps():
        if x0 - 0.01 <= x <= x1 + 0.01 and y0 - 0.01 <= y <= y1 + 0.01:
            r = k.line_trace_component(unreal.Vector(x*100, y*100, 200000), unreal.Vector(x*100, y*100, -200000), True, False, False)
            if r: return r[0].z/100.0
    return 0.0
def gmin(x, y, r):
    """lowest ground under a footprint radius r (m)"""
    return min(ground(x+dx*r, y+dy*r) for dx in (-1,0,1) for dy in (-1,0,1))
def spawn(mesh, label, folder, x, y, z, yaw=0, scale=(1,1,1), pitch=0, roll=0, mats=None, collide=True):
    m = unreal.load_asset(mesh)
    a = EAS.spawn_actor_from_object(m, unreal.Vector(x*100, y*100, z*100), unreal.Rotator(roll=roll, pitch=pitch, yaw=yaw))
    a.set_actor_label(label); a.set_folder_path(folder)
    a.set_actor_scale3d(unreal.Vector(*scale))
    c = a.static_mesh_component
    if mats:
        for i, mt in enumerate(mats):
            if mt: c.set_material(i, unreal.load_asset(mt))
    if not collide: c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    return a
def clear(prefix):
    n = 0
    for a in EAS.get_all_level_actors():
        if a.get_actor_label().startswith(prefix): EAS.destroy_actor(a); n += 1
    return n
def save():
    return unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
def rot(dx, dy, yaw):
    r = math.radians(yaw); return dx*math.cos(r) - dy*math.sin(r), dx*math.sin(r) + dy*math.cos(r)

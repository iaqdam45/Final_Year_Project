import sys, importlib, math, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit
EAS = hv.EAS
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))["paths"]
def segd(px, py, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; Ls = dx*dx + dy*dy; t = max(0, min(1, ((px-a[0])*dx + (py-a[1])*dy)/Ls)); return math.hypot(px - a[0] - dx*t, py - a[1] - dy*t)
def bbox_clear(a, paths):
    """min distance (m) from the actor's 2D bounding box to the path polylines (approx: box corners + centre + edge midpoints)"""
    o, e = a.get_actor_bounds(False); pts = [(o.x + sx*e.x, o.y + sy*e.y) for sx in (-1, 0, 1) for sy in (-1, 0, 1)]
    return min(segd(px/100, py/100, p, q) for px, py in pts for pts_ in paths for p, q in zip(pts_, pts_[1:]))
def prune(prefixes, paths, clear):
    n = 0
    for a in list(EAS.get_all_level_actors()):
        if a.get_actor_label().startswith(prefixes) and isinstance(a, unreal.StaticMeshActor):
            if a.static_mesh_component.get_collision_enabled() == unreal.CollisionEnabled.NO_COLLISION: continue
            if bbox_clear(a, paths) < clear: EAS.destroy_actor(a); n += 1
    return n
print("forest choke pruned", prune(("Forest_Choke",), [L["forest_loop"]], 1.25))
print("trail outcrops pruned", prune(("Trail_Outcrop", "Trail_Edge", "Trail_Cairn"), [L["trail"]], 2.0))
print("watch-post pruned", prune(("DV_Post",), [L["dark"]], 2.0))
# ---- cliff: fixed ledge slab after crumbling piece 4
hv.clear("Cliff_LedgeFill")
p4 = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "CrumblingLedge_Piece_4"][0]
o, e = p4.get_actor_bounds(False); yaw = p4.get_actor_rotation().yaw; ux, uy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
ztop = (o.z + e.z)/100; cx, cy = o.x/100, o.y/100
sx0, sy0 = cx + ux*1.45, cy + uy*1.45
t = 0.5
while t < 10 and hv.ground(sx0 + ux*t, sy0 + uy*t) < ztop - 0.3: t += 0.25
zend = hv.ground(sx0 + ux*t, sy0 + uy*t); Ln = t + 0.8
slab = unreal.load_asset("/Game/HunzaValley/Meshes/Rocks/SM_HV_yh4kdib"); sb = slab.get_bounding_box()
sc = (Ln*100/(sb.max.x - sb.min.x), 2.4*100/(sb.max.y - sb.min.y), 0.5*100/(sb.max.z - sb.min.z))
pitch = math.degrees(math.atan2(zend - ztop, Ln)); mx, my = sx0 + ux*Ln/2, sy0 + uy*Ln/2
bx, by = (sb.min.x + sb.max.x)/200*sc[0], (sb.min.y + sb.max.y)/200*sc[1]; dx, dy = hv.rot(bx, by, yaw)
a = hv.spawn("/Game/HunzaValley/Meshes/Rocks/SM_HV_yh4kdib", "Cliff_LedgeFill", "Env/CliffPath", mx - dx, my - dy, (ztop + zend)/2 - 0.5 - sb.min.z/100*sc[2],
             yaw=yaw, pitch=pitch, scale=sc, mats=["/Game/HunzaEnv/Materials/MI_Hunza_Rock_yh4kdib"])
print("ledge fill: start z %.2f end z %.2f length %.2f pitch %.1f" % (ztop, zend, Ln, pitch))
# ---- shrine: extra steps down to the ground on the arrival side
FF = hv.ground(560, 50); F = kit.Frame(560, 50, FF, 60, "Env/Shrine/Platform", "Shrine_Step")
top = 0.2; y = 8.6; k = 0
while k < 8:
    g = min(hv.ground(*F.w(dx_, y + 0.3)) for dx_ in (-2, 0, 2)) - FF
    if top - g <= 0.38: break
    top -= 0.33; y += 0.6
    F.box(0, y, g - 0.6, top, 4.0 + 0.4*k, 0.62, "Stone_grey"); k += 1
print("shrine extra steps", k)
print("saved", hv.save())

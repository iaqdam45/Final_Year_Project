import unreal, json, math
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); out = []; skip = 0
SKIPF = ("Trees", "Undergrowth", "Fog", "Backdrop", "Landscape", "Lighting", "Locations", "Blockers")
for a in EAS.get_all_level_actors():
    if not isinstance(a, unreal.StaticMeshActor): continue
    f = str(a.get_folder_path())
    if any(s in f for s in SKIPF) or a.get_actor_label().startswith(("FBlock", "Env_River")): skip += 1; continue
    c = a.static_mesh_component; m = c.static_mesh
    if not m or not c.is_visible(): skip += 1; continue
    bb = m.get_bounding_box(); t = a.get_actor_transform()
    cs = []
    for x in (bb.min.x, bb.max.x):
        for y in (bb.min.y, bb.max.y):
            for z in (bb.min.z, bb.max.z):
                p = t.transform_location(unreal.Vector(x, y, z)); cs.append((p.x/100, p.y/100, p.z/100))
    xs = [p[0] for p in cs]; ys = [p[1] for p in cs]
    if max(xs) - min(xs) > 250 or max(ys) - min(ys) > 250: skip += 1; continue
    # oriented footprint from the transformed local x/y axes
    fx = a.get_actor_rotation().yaw; yaw = fx
    sc = a.get_actor_scale3d(); ctr = t.transform_location(unreal.Vector((bb.min.x + bb.max.x)/2, (bb.min.y + bb.max.y)/2, bb.min.z))
    ex = abs((bb.max.x - bb.min.x)/200*sc.x); ey = abs((bb.max.y - bb.min.y)/200*sc.y)
    out.append([round(ctr.x/100, 2), round(ctr.y/100, 2), round(yaw, 1), round(ex, 2), round(ey, 2), round(min(p[2] for p in cs), 2), round(max(p[2] for p in cs), 2), f])
json.dump(out, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p6/footprints.json", "w"))
print(len(out), "skipped", skip)

import sys, math, unreal, collections; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; world = unreal.EditorLevelLibrary.get_editor_world()
LC = hv._lcomps(); BK = {}
for c in LC:
    for i in range(int(c[0]//64) - 1, int(c[1]//64) + 2):
        for j in range(int(c[2]//64) - 1, int(c[3]//64) + 2): BK.setdefault((i, j), []).append(c)
def ground(x, y):
    for x0, x1, y0, y1, k in BK.get((int(x//64), int(y//64)), ()):
        if x0 - 0.01 <= x <= x1 + 0.01 and y0 - 0.01 <= y <= y1 + 0.01:
            r = k.line_trace_component(unreal.Vector(x*100, y*100, 200000), unreal.Vector(x*100, y*100, -200000), True, False, False)
            if r: return r[0].z/100.0
    return -9999
out = []
for a in EAS.get_all_level_actors():
    if not isinstance(a, unreal.StaticMeshActor): continue
    f = str(a.get_folder_path()); l = a.get_actor_label()
    if not f.startswith("Env/") or "Blockers" in f or l.startswith(("FBlock", "Env_River")) or not a.static_mesh_component.is_visible(): continue
    if not any(k in f + l for k in ("Rock", "Stone", "Boulder", "Scree", "Gorge", "Outcrop", "Edge", "Trees", "Undergrowth", "Rubble", "Cairn", "Props", "StormDamage", "Debris")): continue
    o, e = a.get_actor_bounds(False)
    if e.x > 15000 or e.y > 15000: continue
    bot = (o.z - e.z)/100; top = (o.z + e.z)/100
    gs = [ground((o.x + sx*e.x*0.8)/100, (o.y + sy*e.y*0.8)/100) for sx in (-1, -0.5, 0, 0.5, 1) for sy in (-1, -0.5, 0, 0.5, 1)]
    if bot <= max(gs) + 0.15: continue
    # resting on something else? trace a few points down from just above the bottom
    sup = False
    for sx, sy in ((0, 0), (-0.5, -0.5), (0.5, 0.5), (-0.5, 0.5), (0.5, -0.5)):
        p = unreal.Vector(o.x + sx*e.x, o.y + sy*e.y, o.z - e.z + 30)
        r = unreal.SystemLibrary.line_trace_multi(world, p, unreal.Vector(p.x, p.y, p.z - 150), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [a], unreal.DrawDebugTrace.NONE, True)
        if r and any(h.to_tuple()[9] is not None and h.to_tuple()[9] != a for h in r): sup = True; break
    if not sup: out.append((f, l, round(bot - max(gs), 2)))
c = collections.Counter(x[0] for x in out); print(len(out), sorted(c.items(), key=lambda t: -t[1])[:30])
for x in sorted(out, key=lambda t: -t[2])[:40]: print(x)

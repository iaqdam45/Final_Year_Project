import sys, json, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/p4"); import hv
P = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/esc/paths.json"))
SL = unreal.SystemLibrary; V = unreal.Vector; OT = [unreal.ObjectTypeQuery.OBJECT_TYPE_QUERY1, unreal.ObjectTypeQuery.OBJECT_TYPE_QUERY2]
bad = []; n = 0
for name, pts in P.items():
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); k = int(L/2)+1
        for t in range(k):
            x0 = a[0]+(b[0]-a[0])*t/k; y0 = a[1]+(b[1]-a[1])*t/k; x1 = a[0]+(b[0]-a[0])*(t+1)/k; y1 = a[1]+(b[1]-a[1])*(t+1)/k
            g0 = hv.ground(x0, y0)+1.5; g1 = hv.ground(x1, y1)+1.5; n += 1
            r = SL.capsule_trace_multi_for_objects(hv.world, V(x0*100,y0*100,g0*100), V(x1*100,y1*100,g1*100), 32, 76, OT, False, [], unreal.DrawDebugTrace.NONE, True)
            for h in (r or []):
                for v in h.to_tuple():
                    if isinstance(v, unreal.Actor):
                        if v.get_actor_label().startswith("EscBlock"): bad.append((name, round(x0), round(y0), v.get_actor_label()))
                        break
# overlap at every LOC_ / PlayerStart
for a in hv.EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith("LOC_") or isinstance(a, unreal.PlayerStart):
        p = a.get_actor_location()
        r = SL.capsule_trace_multi_for_objects(hv.world, p, p + V(0,0,1), 32, 76, OT, False, [], unreal.DrawDebugTrace.NONE, True)
        for h in (r or []):
            for v in h.to_tuple():
                if isinstance(v, unreal.Actor):
                    if v.get_actor_label().startswith("EscBlock"): bad.append((l, v.get_actor_label()))
                    break
print("path sweeps", n, "wall hits on routes", len(bad)); print(bad[:20])

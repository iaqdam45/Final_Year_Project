import sys, json, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/p4"); import hv
W = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/esc/wA.json"))
SL = unreal.SystemLibrary; V = unreal.Vector
OT = [unreal.ObjectTypeQuery.OBJECT_TYPE_QUERY1, unreal.ObjectTypeQuery.OBJECT_TYPE_QUERY2]  # WorldStatic, WorldDynamic
tot = 0; miss = []; hitlab = {}
for i, (x1, y1, x2, y2, z0, z1) in enumerate(W):
    L = math.hypot(x2-x1, y2-y1) or 1; nx, ny = -(y2-y1)/L, (x2-x1)/L
    for t in (0.0, 0.5, 1.0):
        x = x1+(x2-x1)*t; y = y1+(y2-y1)*t
        for up in (1.2, 4.0):
            g = max(hv.ground(x+nx*4, y+ny*4), hv.ground(x-nx*4, y-ny*4), hv.ground(x, y)) + up
            a = V((x+nx*4)*100, (y+ny*4)*100, g*100); b = V((x-nx*4)*100, (y-ny*4)*100, g*100)
            r = SL.capsule_trace_multi_for_objects(hv.world, a, b, 32, 76, OT, False, [], unreal.DrawDebugTrace.NONE, True)
            tot += 1
            hit = None; labs = []
            for h in (r or []):
                for v in h.to_tuple():
                    if isinstance(v, unreal.Actor): labs.append(v.get_actor_label()); break
            e = [l for l in labs if l.startswith("EscBlock")]
            hit = e[0] if e else (labs[0] if labs else None)
            if not hit or not hit.startswith("EscBlock"):
                miss.append((i, round(t,1), up, hit))
            else: hitlab[hit] = 1
print("sweeps", tot, "hit EscBlock", tot-len(miss), "distinct walls hit", len(hitlab))
for m in miss[:40]: print("miss", m)

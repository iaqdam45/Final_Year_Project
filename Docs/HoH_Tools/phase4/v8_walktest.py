import sys, importlib, math, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, vdata
for m in (hv, vdata): importlib.reload(m)
world = hv.world
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
ls = [a for a in hv.EAS.get_all_level_actors() if isinstance(a, unreal.LandscapeProxy)]
def zfloor(x, y, zhint=None):
    # top of whatever the player stands on: trace down from above, ignoring nothing
    top = (zhint if zhint is not None else hv.ground(x, y)) + 1.2
    r = unreal.SystemLibrary.line_trace_single(world, unreal.Vector(x*100, y*100, top*100), unreal.Vector(x*100, y*100, (top - 4)*100),
        unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    if r is None: return hv.ground(x, y)
    t = r.to_tuple(); return t[4].z/100
def walk(name, pts, step=0.8):
    hits = []; z = None
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L/step))
        for i in range(n):
            x0, y0 = a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n
            x1, y1 = a[0] + (b[0]-a[0])*(i+1)/n, a[1] + (b[1]-a[1])*(i+1)/n
            z0 = zfloor(x0, y0, z); z1 = zfloor(x1, y1, z0); z = z1
            if z1 - z0 > 0.55: hits.append(("step %.2f m" % (z1-z0), round(x1, 1), round(y1, 1))); continue
            s = unreal.Vector(x0*100, y0*100, (z0 + 0.5 + 0.88)*100); e = unreal.Vector(x1*100, y1*100, (max(z0, z1) + 0.5 + 0.88)*100)
            r = unreal.SystemLibrary.capsule_trace_single(world, s, e, 34, 76, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, ls, unreal.DrawDebugTrace.NONE, True)
            if r is not None:
                t = r.to_tuple()
                act = t[9] if len(t) > 9 else None
                hits.append((act.get_actor_label() if act else "?", round(x1, 1), round(y1, 1)))
    print(("OK   " if not hits else "BLOCK") + " " + name + ("" if not hits else " -> %s" % hits[:4]))
    return hits
P = vdata.PATHS
walk("entrance->square", P["entr_ctr"])
walk("square->east gate->cliff", P["street_E"] + [(140, 122)])
walk("side street", P["side_SW"])
walk("north exit", P["north"])
walk("trail_in", P["trail_in"])
walk("to warehouse", P["warehouse"][:-1] + [(-218, 70), (-224.0, 67.5)])
walk("breach->interior", [(-224.0, 69.5), (-225.1, 66.1), (-230.0, 61.9), (-228.6, 56.5)])
h = walk("main doors (must BLOCK)", [(-240.0, 68.1), (-237.5, 65.9), (-233.0, 61.8)])
for hh in H:
    dx, dy = hh["door"]; r = math.radians(hh["yaw"]); ny = (-math.sin(r)*hh["ds"], math.cos(r)*hh["ds"])
    inside = (dx - ny[0]*(1.2 + hh["d"]/2), dy - ny[1]*(1.2 + hh["d"]/2))
    walk("door " + hh["label"], [(dx + ny[0]*1.5, dy + ny[1]*1.5), (dx, dy), inside], step=0.5)

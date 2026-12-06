import sys, importlib, math, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit
importlib.reload(hv)
world = unreal.EditorLevelLibrary.get_editor_world(); EAS = hv.EAS
ls = [a for a in EAS.get_all_level_actors() if isinstance(a, unreal.LandscapeProxy)]
A = {a.get_actor_label(): a for a in EAS.get_all_level_actors()}
def zfloor(x, y, zhint=None):
    top = (zhint if zhint is not None else hv.ground(x, y)) + 1.2
    r = unreal.SystemLibrary.line_trace_single(world, unreal.Vector(x*100, y*100, top*100), unreal.Vector(x*100, y*100, (top - 4)*100),
        unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    return hv.ground(x, y) if r is None else r.to_tuple()[4].z/100
def walk(name, pts, step=0.8, hh=76, quiet=False):
    hits = []; z = None; maxstep = 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L/step))
        for i in range(n):
            x0, y0 = a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n
            x1, y1 = a[0] + (b[0]-a[0])*(i+1)/n, a[1] + (b[1]-a[1])*(i+1)/n
            z0 = zfloor(x0, y0, z); z1 = zfloor(x1, y1, z0); z = z1; maxstep = max(maxstep, z1 - z0)
            if z1 - z0 > 0.55: hits.append(("step %.2f m" % (z1-z0), round(x1, 1), round(y1, 1))); continue
            c = hh/100.0 + 0.03 if hh < 76 else 0.5 + 0.88
            s = unreal.Vector(x0*100, y0*100, (z0 + c)*100); e = unreal.Vector(x1*100, y1*100, (max(z0, z1) + c)*100)
            r = unreal.SystemLibrary.capsule_trace_single(world, s, e, 34, hh, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, ls, unreal.DrawDebugTrace.NONE, True)
            if r is not None:
                t = r.to_tuple(); act = t[9] if len(t) > 9 else None
                hits.append((act.get_actor_label() if act else "?", round(x1, 1), round(y1, 1)))
    if not quiet: print(("OK   " if not hits else "BLOCK") + " " + name + " (max rise %.2f)" % maxstep + ("" if not hits else " -> %s" % hits[:4]))
    return hits
F0 = kit.Frame(-384, -124, 200.2, 129, "", "")
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))["paths"]
def loc(n): p = A[n].get_actor_location(); return (p.x/100, p.y/100)
walk("forest in", L["forest_in"])
walk("forest loop", L["forest_loop"])
walk("forest stash spur", [(-57, -356), (-95, -390), loc("LOC_ForestStash")])
walk("trail in", L["trail_in"]); walk("trail -> hut door", L["trail"][:-1] + [F0.w(7.5, 6.5), F0.w(7.5, -7.5), loc("LOC_BabaHut")])
for i in (1, 2, 3):
    fp = A["Trail_Shelter%d_FirePit" % i].get_actor_location(); s = loc("LOC_Shelter_%d" % i)
    walk("into shelter %d" % i, [(s[0] + (s[0] - fp.x/100)*2.5, s[1] + (s[1] - fp.y/100)*2.5), s])
F = kit.Frame(-384, -124, 200.2, 129, "", "")
walk("hut door -> carving wall", [loc("LOC_BabaHut"), F.w(0, -5.0), F.w(0, -2.0), loc("LOC_HutCarvingWall")], step=0.5)
walk("hut descent", L["descent"])
walk("cliff path (incl. crumbling slabs)", L["cliff"][:-1] + [(530, 64)])
Sh = kit.Frame(560, 50, 0, 60, "", "")
walk("shrine steps -> altar", [Sh.w(0, 14), Sh.w(0, 9), Sh.w(0, 4), Sh.w(1.8, 0)], step=0.5)
walk("gorge -> clearing", [Sh.w(-6, -4)] + L["dark"][1:])
walk("clearing -> plaza (carved route, between pedestals 1/2)", [(672, -275), (712, -355), (737, -394), loc("LOC_ValleyGate")])
for n in ("LOC_Rune_Open", "LOC_Rune_Fight", "LOC_Rune_Crouch" if False else "LOC_ValleyGate"): pass
walk("plaza -> pedestals", [loc("LOC_ValleyGate"), (744, -405), loc("LOC_Rune_Open")])
g = A["Gate_DarkValley"].get_actor_location(); gy = math.radians(-73)
h = walk("through the closed gate (must BLOCK)", [(g.x/100 - math.cos(gy)*5, g.y/100 - math.sin(gy)*5), (g.x/100 + math.cos(gy)*5, g.y/100 + math.sin(gy)*5)], quiet=True)
print(("OK   " if h else "FAIL ") + " gate blocks: %s" % (h[:1]))
walk("behind gate -> curved corridor -> arena -> arch", [(758, -450), (767, -475), (769.5, -481), (773.5, -487.5), (778, -494), (780, -500), (782, -523), (788, -538)])
# crouch overhang: standing must block, crouched must pass
c = A["Rune_CrouchOverhang_Roof"]; o, e = c.get_actor_bounds(False); rc = loc("LOC_Rune_Crouch")
yawc = math.radians(c.get_actor_rotation().yaw); ux, uy = math.cos(yawc), math.sin(yawc)
seg = [(o.x/100 - ux*(e.x/100 + 2), o.y/100 - uy*(e.x/100 + 2)) if abs(ux) > abs(uy) else (o.x/100, o.y/100 + 6), rc]
hs = walk("crouch overhang standing (must BLOCK)", [(o.x/100, o.y/100 + 7), rc], quiet=True)
hc = walk("crouch overhang crouched", [(o.x/100, o.y/100 + 7), rc], hh=55, quiet=True)
print(("OK   " if hs else "FAIL ") + " crouch: standing blocked=%s, " % bool(hs) + ("crouched passes" if not hc else "crouched BLOCKED %s" % hc[:2]))
# jump steps: rises
st = sorted([a for a in EAS.get_all_level_actors() if a.get_actor_label().startswith("Rune_JumpStep_")], key=lambda a: a.get_actor_label())
tops = [(a.get_actor_bounds(False)[0].z + a.get_actor_bounds(False)[1].z)/100 for a in st]
rises = [round(b - a, 2) for a, b in zip([104.0] + tops, tops)] + [round(109.5 - tops[-1], 2)]
print(("OK   " if max(rises) <= 1.0 else "FAIL ") + " jump steps rises %s (jump apex 1.27 m)" % rises)
# gorge minimum clear width (capsule fits?)
mn = 99
for a, b in zip(L["dark"][1:], L["dark"][2:]):
    n = int(math.dist(a, b)/3)
    for i in range(n):
        x, y = a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n; d = math.dist(a, b); nx, ny = -(b[1]-a[1])/d, (b[0]-a[0])/d; gz = hv.ground(x, y)
        w = 0
        for s in (-1, 1):
            k = 0.0
            while k < 8 and hv.ground(x + nx*s*k, y + ny*s*k) < gz + 1.0: k += 0.25
            w += k
        mn = min(mn, w)
print("gorge min walkable width %.2f m" % mn)

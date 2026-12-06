import sys, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv
exec(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4/v19b_fix.py").read().split("# path line")[0].replace('hv.clear("Cliff_LedgeFillStart")', 'hv.clear("Cliff_LedgeFill_")'))
for a in list(hv.EAS.get_all_level_actors()):
    if a.get_actor_label() == "Cliff_LedgeFill": hv.EAS.destroy_actor(a)
def P(x): t = (x - 400)/70; return (400 + 70*t, 118 - 26*t)
p0 = P(402.2); p1 = P(406.4)
slab_between("Cliff_LedgeFill", p0, 90.31, p1, hv.ground(*p1) + 0.03)
w = unreal.EditorLevelLibrary.get_editor_world(); z = None; mx = 0
x = 399.0
while x < 409:
    px, py = P(x); r = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(px*100, py*100, 9300), unreal.Vector(px*100, py*100, 8800), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    zz = r.to_tuple()[4].z/100
    if z is not None: mx = max(mx, zz - z)
    z = zz; x += 0.4
print("max rise across exit %.2f" % mx, "saved", hv.save())

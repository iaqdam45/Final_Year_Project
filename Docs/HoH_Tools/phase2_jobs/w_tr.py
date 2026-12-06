import unreal
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
W = pl.get_world()
def g(x, y):
    hit = unreal.SystemLibrary.line_trace_single(W, unreal.Vector(x * 100, y * 100, 200000), unreal.Vector(x * 100, y * 100, -50000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [pl], unreal.DrawDebugTrace.NONE, True)
    if not hit: return None
    t = hit.to_tuple(); return round(t[4].z / 100, 1), (t[9].get_name() if t[9] else None), (t[10].get_name() if t[10] else None)
for p in [(803, -425), (803, -420), (795, -425), (790, -415), (752, -412), (803, -436), (760, -400), (810, -425), (800, -430)]:
    print(p, g(*p))

import unreal
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
w = unreal.EditorLevelLibrary.get_editor_world()
ign = [a for a in EAS.get_all_level_actors() if not isinstance(a, unreal.Landscape)]
def g(x, y):
    hit = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(x * 100, y * 100, 200000), unreal.Vector(x * 100, y * 100, -20000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, ign, unreal.DrawDebugTrace.NONE, True)
    return hit.to_tuple()[4].z / 100.0 if hit else -999
print("     " + " ".join("%5d" % x for x in range(690, 821, 6)))
for y in range(-470, -385, 4):
    print("%5d" % y + " ".join("%5.0f" % g(x, y) for x in range(690, 821, 6)))

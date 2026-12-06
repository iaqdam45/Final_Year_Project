import unreal, time
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
D = "/Game/HunzaValley/Terrain"
w = unreal.EditorLevelLibrary.get_editor_world()
rt = unreal.load_asset(D + "/RT_HV_HeightImport"); m = unreal.load_asset(D + "/M_HV_HeightmapBlit")
unreal.RenderingLibrary.draw_material_to_render_target(w, rt, m)
L = [a for a in EAS.get_all_level_actors() if isinstance(a, unreal.Landscape)][0]
t0 = time.time()
print("import", L.landscape_import_heightmap_from_render_target(rt, False, 0), "%.1fs" % (time.time() - t0))
ign = [a for a in EAS.get_all_level_actors() if not isinstance(a, unreal.Landscape)]
def h(x, y):
    hit = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(x*100, y*100, 200000), unreal.Vector(x*100, y*100, -200000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, ign, unreal.DrawDebugTrace.NONE, True)
    return round(hit.to_tuple()[4].z / 100.0, 2) if hit else None
for n, x, y in [("start", 250, 600), ("square", -80, 160), ("hut", -380, -120), ("shrine", 560, 50), ("arena", 782, -523), ("river", 160, 472), ("peak?", -700, -620)]:
    print(n, h(x, y))
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

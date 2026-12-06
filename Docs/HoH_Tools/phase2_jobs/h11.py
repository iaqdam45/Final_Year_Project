import unreal
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
w = unreal.EditorLevelLibrary.get_editor_world()
a = [x for x in EAS.get_all_level_actors() if x.get_actor_label() == "BD_HV_BackdropRange"][0]
ign = [x for x in EAS.get_all_level_actors() if x != a]
def h(x, y):
    hit = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(x*100, y*100, 900000), unreal.Vector(x*100, y*100, -10000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, ign, unreal.DrawDebugTrace.NONE, True)
    return round(hit.to_tuple()[4].z/100) if hit else None
c = a.static_mesh_component; c.set_collision_profile_name("BlockAll")
print("raka +y", h(700, 8600), "raka -y", h(700, -8600), "lady", h(-1900, -5300), h(-1900, 5300))
c.set_collision_profile_name("NoCollision")

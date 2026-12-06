import unreal
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
a = [x for x in EAS.get_all_level_actors() if x.get_actor_label() == "BD_HV_BackdropRange"][0]
a.set_actor_hidden_in_game(True); a.static_mesh_component.set_visibility(False)
print("hidden")

import unreal, time
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ok = les.new_level("/Game/Maps/L_HunzaValley", False)
w = unreal.EditorLevelLibrary.get_editor_world()
print("new_level", ok, w.get_path_name(), "actors", [a.get_name() for a in EAS.get_all_level_actors()])
ws = w.get_world_settings()
ws.set_editor_property("default_game_mode", unreal.load_class(None, "/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C"))
print("gm", ws.get_editor_property("default_game_mode"))
src = unreal.load_asset("/Game/MWLandscapeAutoMaterial/Maps/LandscapeAutoMaterial_MountainRange_Example")
mp = "/Game/MWLandscapeAutoMaterial/Maps/LandscapeAutoMaterial_MountainRange_Example.LandscapeAutoMaterial_MountainRange_Example:PersistentLevel."
land = [a for a in unreal.ObjectIterator(unreal.Landscape) if a.get_path_name().startswith(mp)][0]
print("src", land.get_name(), land.get_actor_location(), land.get_actor_scale3d(), land.get_editor_property("landscape_material"))
t0 = time.time()
new = EAS.duplicate_actors([land], w, unreal.Vector(0, 0, 0))
print("dup %.1fs" % (time.time()-t0), new)
L = new[0]
L.set_actor_label("LS_HunzaValley")
L.set_actor_location(unreal.Vector(-100800.0, -100800.0, 0.0), False, False)
L.set_actor_scale3d(unreal.Vector(100.0, 100.0, 400.0))
L.set_folder_path("Env/Landscape")
print("comps", len(L.get_components_by_class(unreal.LandscapeComponent)), "bounds", L.get_actor_bounds(False))
print("target layers", L.get_target_layer_names())
print("save", les.save_current_level())

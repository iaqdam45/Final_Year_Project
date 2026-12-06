import unreal
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
w = unreal.EditorLevelLibrary.get_editor_world()
src = unreal.load_asset("/Game/levels/GameLevel_Backup")
mp = "/Game/levels/GameLevel_Backup.GameLevel_Backup:PersistentLevel."
want = ["DirectionalLight", "SkyLight", "SkyAtmosphere", "VolumetricCloud", "ExponentialHeightFog", "PPV_Gameplay"]
acts = [a for a in unreal.ObjectIterator(unreal.Actor) if a.get_path_name().startswith(mp) and a.get_actor_label() in want]
print("found", [a.get_actor_label() for a in acts])
new = EAS.duplicate_actors(acts, w, unreal.Vector(0, 0, 0))
for a in new:
    a.set_folder_path("Lighting")
    print("copied", a.get_actor_label(), a.get_actor_location())
print("dirty backup?", [p.get_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()])
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

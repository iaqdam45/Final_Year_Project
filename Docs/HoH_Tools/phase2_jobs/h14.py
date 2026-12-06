import unreal
AT = unreal.AssetToolsHelpers.get_asset_tools(); EAL = unreal.EditorAssetLibrary
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
SP = r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh"
mi = unreal.load_asset("/Game/HunzaEnv/Materials/MI_Hunza_Backdrop")
for nm in ["SM_HV_BackdropRange", "SM_HV_Needle"]:
    t = unreal.AssetImportTask()
    t.set_editor_property("filename", SP + "\\" + nm + ".obj"); t.set_editor_property("destination_path", "/Game/HunzaValley/Meshes")
    t.set_editor_property("destination_name", nm)
    t.set_editor_property("automated", True); t.set_editor_property("replace_existing", True); t.set_editor_property("replace_existing_settings", True); t.set_editor_property("save", False)
    AT.import_asset_tasks([t])
    sm = unreal.load_asset("/Game/HunzaValley/Meshes/" + nm)
    sm.set_material(0, mi)
    ns = sm.get_editor_property("nanite_settings"); ns.set_editor_property("enabled", True); sm.set_editor_property("nanite_settings", ns)
    try: unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).remove_collisions(sm)
    except Exception as e: print(e)
    print(nm, EAL.save_asset("/Game/HunzaValley/Meshes/" + nm, only_if_is_dirty=False))
ex = [x for x in EAS.get_all_level_actors() if x.get_actor_label() == "BD_HV_Needle"]
a = ex[0] if ex else EAS.spawn_actor_from_object(unreal.load_asset("/Game/HunzaValley/Meshes/SM_HV_Needle"), unreal.Vector(-190000, -530000, 35000), unreal.Rotator(0, 0, 0))
a.set_actor_label("BD_HV_Needle"); a.set_folder_path("Env/Backdrop"); a.set_actor_scale3d(unreal.Vector(100, -100, 100))
c = a.static_mesh_component; c.set_collision_profile_name("NoCollision"); c.set_editor_property("can_ever_affect_navigation", False)
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

import unreal, time
AT = unreal.AssetToolsHelpers.get_asset_tools(); EAL = unreal.EditorAssetLibrary
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
SP = r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh"
t2 = unreal.AssetImportTask()
t2.set_editor_property("filename", SP + r"\SM_HV_BackdropRange.obj"); t2.set_editor_property("destination_path", "/Game/HunzaValley/Meshes")
t2.set_editor_property("destination_name", "SM_HV_BackdropRange")
t2.set_editor_property("automated", True); t2.set_editor_property("replace_existing", True); t2.set_editor_property("replace_existing_settings", True); t2.set_editor_property("save", False)
AT.import_asset_tasks([t2])
sm = unreal.load_asset("/Game/HunzaValley/Meshes/SM_HV_BackdropRange")
sm.set_material(0, unreal.load_asset("/Game/HunzaEnv/Materials/MI_Hunza_Backdrop"))
ns = sm.get_editor_property("nanite_settings"); print("nanite", ns.get_editor_property("enabled")); ns.set_editor_property("enabled", True); sm.set_editor_property("nanite_settings", ns)
print(EAL.save_asset("/Game/HunzaValley/Meshes/SM_HV_BackdropRange", only_if_is_dirty=False))
a = [x for x in EAS.get_all_level_actors() if x.get_actor_label() == "BD_HV_BackdropRange"][0]
a.set_actor_scale3d(unreal.Vector(100, -100, 100))
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

import unreal, time
EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
D = "/Game/HunzaValley/Terrain"
SP = r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh"
t = unreal.AssetImportTask()
t.set_editor_property("filename", SP + r"\T_HV_Heightmap.png"); t.set_editor_property("destination_path", D)
t.set_editor_property("automated", True); t.set_editor_property("replace_existing", True); t.set_editor_property("replace_existing_settings", True); t.set_editor_property("save", False)
AT.import_asset_tasks([t])
tex = unreal.load_asset(D + "/T_HV_Heightmap")
print("tex", tex.get_editor_property("compression_settings"), tex.get_editor_property("filter"), tex.get_editor_property("srgb"))
EAL.save_asset(D + "/T_HV_Heightmap", only_if_is_dirty=False)
w = unreal.EditorLevelLibrary.get_editor_world()
rt = unreal.load_asset(D + "/RT_HV_HeightImport"); m = unreal.load_asset(D + "/M_HV_HeightmapBlit")
unreal.RenderingLibrary.draw_material_to_render_target(w, rt, m)
L = [a for a in EAS.get_all_level_actors() if isinstance(a, unreal.Landscape)][0]
print("import", L.landscape_import_heightmap_from_render_target(rt, False, 0))
L.set_editor_property("landscape_material", unreal.load_asset("/Engine/EngineMaterials/WorldGridMaterial"))
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())

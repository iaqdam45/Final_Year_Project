import unreal, time
EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
SP = r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh"
D = "/Game/HunzaValley/Terrain"
# terrain
t = unreal.AssetImportTask()
t.set_editor_property("filename", SP + r"\T_HV_Heightmap.png"); t.set_editor_property("destination_path", D)
t.set_editor_property("automated", True); t.set_editor_property("replace_existing", True); t.set_editor_property("replace_existing_settings", True); t.set_editor_property("save", False)
AT.import_asset_tasks([t]); EAL.save_asset(D + "/T_HV_Heightmap", only_if_is_dirty=False)
w = unreal.EditorLevelLibrary.get_editor_world()
rt = unreal.load_asset(D + "/RT_HV_HeightImport"); m = unreal.load_asset(D + "/M_HV_HeightmapBlit")
unreal.RenderingLibrary.draw_material_to_render_target(w, rt, m)
L = [a for a in EAS.get_all_level_actors() if isinstance(a, unreal.Landscape)][0]
print("terrain import", L.landscape_import_heightmap_from_render_target(rt, False, 0))
# backdrop mesh
MD = "/Game/HunzaValley/Meshes"
t2 = unreal.AssetImportTask()
t2.set_editor_property("filename", SP + r"\SM_HV_BackdropRange.obj"); t2.set_editor_property("destination_path", MD)
t2.set_editor_property("destination_name", "SM_HV_BackdropRange")
t2.set_editor_property("automated", True); t2.set_editor_property("replace_existing", True); t2.set_editor_property("save", False)
t0 = time.time(); AT.import_asset_tasks([t2]); print("obj import %.1fs" % (time.time() - t0), t2.get_editor_property("imported_object_paths"))

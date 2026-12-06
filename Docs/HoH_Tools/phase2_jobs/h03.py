import unreal, time
EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
MEL = unreal.MaterialEditingLibrary
D = "/Game/HunzaValley/Terrain"
SP = r"C:\Users\iaqda\AppData\Local\Temp\claude\s\174061791895\scratchpad\hoh"
t = unreal.AssetImportTask()
t.set_editor_property("filename", SP + r"\T_HV_Heightmap.png"); t.set_editor_property("destination_path", D)
t.set_editor_property("automated", True); t.set_editor_property("replace_existing", True); t.set_editor_property("save", False)
AT.import_asset_tasks([t])
tex = unreal.load_asset(D + "/T_HV_Heightmap")
tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_VECTOR_DISPLACEMENTMAP)
tex.set_editor_property("srgb", False); tex.set_editor_property("filter", unreal.TextureFilter.TF_NEAREST)
tex.set_editor_property("mip_gen_settings", unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS)
tex.set_editor_property("lod_group", unreal.TextureGroup.TEXTUREGROUP_PIXELS2D); tex.set_editor_property("never_stream", True)
print("tex", tex.blueprint_get_size_x(), tex.blueprint_get_size_y())
if not EAL.does_asset_exist(D + "/M_HV_HeightmapBlit"):
    EAL.duplicate_asset("/Game/MainMenu/Terrain/M_MM_HeightmapBlit", D + "/M_HV_HeightmapBlit")
    EAL.duplicate_asset("/Game/MainMenu/Terrain/RT_MM_HeightImport", D + "/RT_HV_HeightImport")
m = unreal.load_asset(D + "/M_HV_HeightmapBlit")
for e in [o for o in unreal.ObjectIterator(unreal.MaterialExpressionTextureSample) if o.get_outer() == m]:
    e.set_editor_property("texture", tex)
MEL.recompile_material(m)
rt = unreal.load_asset(D + "/RT_HV_HeightImport")
rt.set_editor_property("size_x", 2017); rt.set_editor_property("size_y", 2017)
print("rt", rt.get_editor_property("size_x"), rt.get_editor_property("render_target_format"), MEL.get_used_textures(m))
for p in [D + "/T_HV_Heightmap", D + "/M_HV_HeightmapBlit", D + "/RT_HV_HeightImport"]:
    print("save", p, EAL.save_asset(p, only_if_is_dirty=False))

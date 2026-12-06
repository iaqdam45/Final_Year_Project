import unreal
EAL = unreal.EditorAssetLibrary
t = unreal.AssetImportTask(); t.filename = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p6/T_HV_MaskC.png"; t.destination_path = "/Game/HunzaValley/Terrain"
t.automated = True; t.replace_existing = True; t.save = False
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
a = unreal.load_asset("/Game/HunzaValley/Terrain/T_HV_MaskA"); c = unreal.load_asset("/Game/HunzaValley/Terrain/T_HV_MaskC")
for p in ("compression_settings", "srgb", "mip_gen_settings", "filter", "lod_group", "never_stream", "address_x", "address_y"):
    try: c.set_editor_property(p, a.get_editor_property(p)); print(p, a.get_editor_property(p))
    except Exception as e: print(p, "skip", e)
print(EAL.save_asset("/Game/HunzaValley/Terrain/T_HV_MaskC", only_if_is_dirty=False))

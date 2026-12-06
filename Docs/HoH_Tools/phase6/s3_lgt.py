import unreal
EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary; D = "/Game/HunzaValley/Foliage"
MUL = {"DryTufts": 1.9, "GreenGrass": 1.2, "SmallStones": 1.0, "PathClutter": 1.0}
for n, k in MUL.items():
    dst = D + "/LGT_HV_" + n
    if not EAL.does_asset_exist(dst): EAL.duplicate_asset("/Game/HunzaEnv/Foliage/LGT_Hunza_" + n, dst)
    gt = unreal.load_asset(dst); vs = gt.get_editor_property("grass_varieties"); src = unreal.load_asset("/Game/HunzaEnv/Foliage/LGT_Hunza_" + n).get_editor_property("grass_varieties")
    for v, s in zip(vs, src):
        d = v.get_editor_property("grass_density"); d.set_editor_property("default", s.get_editor_property("grass_density").get_editor_property("default") * k); v.set_editor_property("grass_density", d)
    gt.set_editor_property("grass_varieties", vs); EAL.save_asset(dst, only_if_is_dirty=False)
m = unreal.load_asset("/Game/HunzaValley/Materials/M_HV_Landscape")
for e in MEL.get_material_expressions(m):
    if e.get_class().get_name() == "MaterialExpressionLandscapeGrassOutput":
        gis = e.get_editor_property("grass_types")
        for gi in gis: gi.set_editor_property("grass_type", unreal.load_asset(D + "/LGT_HV_" + str(gi.get_editor_property("name"))))
        e.set_editor_property("grass_types", gis)
MEL.recompile_material(m); print(EAL.save_asset("/Game/HunzaValley/Materials/M_HV_Landscape", only_if_is_dirty=False))

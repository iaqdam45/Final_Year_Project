import unreal
EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary; D = "/Game/HunzaValley/Foliage"
MUL = {"DryTufts": 3.0, "GreenGrass": 1.5, "SmallStones": 1.6, "PathClutter": 1.2}
for n, k in MUL.items():
    dst = D + "/LGT_HV_" + n
    if not EAL.does_asset_exist(dst): EAL.duplicate_asset("/Game/HunzaEnv/Foliage/LGT_Hunza_" + n, dst)
    gt = unreal.load_asset(dst); vs = gt.get_editor_property("grass_varieties"); src = unreal.load_asset("/Game/HunzaEnv/Foliage/LGT_Hunza_" + n).get_editor_property("grass_varieties")
    for v, s in zip(vs, src):
        d = v.get_editor_property("grass_density"); d.set_editor_property("default", s.get_editor_property("grass_density").get_editor_property("default") * k); v.set_editor_property("grass_density", d)
    gt.set_editor_property("grass_varieties", vs); EAL.save_asset(dst, only_if_is_dirty=False)

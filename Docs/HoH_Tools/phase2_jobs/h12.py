import unreal
EAL = unreal.EditorAssetLibrary
sm = unreal.load_asset("/Game/HunzaValley/Meshes/SM_HV_BackdropRange")
sm.set_material(0, unreal.load_asset("/Game/HunzaEnv/Materials/MI_Hunza_Backdrop"))
print(EAL.save_asset("/Game/HunzaValley/Meshes/SM_HV_BackdropRange", only_if_is_dirty=False))

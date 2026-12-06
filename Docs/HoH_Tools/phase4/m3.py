import unreal
EAL = unreal.EditorAssetLibrary; AT = unreal.AssetToolsHelpers.get_asset_tools(); MEL = unreal.MaterialEditingLibrary; T = unreal.load_asset
print([p for p in EAL.list_assets("/Game/StarterContent/Textures", False, False) if "Wood" in p])
parent = T("/Game/HunzaValley/Materials/M_HV_Kit")
SS = "/Game/assets/house/house/019_Sandy_Ancient_Stone_"
SOIL = "/Game/Fab/Megascans/Surfaces/Stony_Soil_sbygpsp0/Medium/sbygpsp0_tier_2/Textures/T_sbygpsp0_2K_"
W = "/Game/StarterContent/Textures/T_Wood_Walnut_"
specs = {
 "StoneWarm": (SS+"BaseColor", SS+"Normal", 1.6, (1.0, 0.93, 0.82), 0.6),
 "StoneGrey": (SS+"BaseColor", SS+"Normal", 1.6, (0.78, 0.78, 0.76), 0.6),
 "StoneDark": (SS+"BaseColor", SS+"Normal", 1.4, (0.42, 0.40, 0.38), 0.6),
 "Mud":       (SOIL+"B", SOIL+"N", 3.0, (1.25, 1.08, 0.88), 0.35),
 "MudLight":  (SOIL+"B", SOIL+"N", 3.0, (1.55, 1.42, 1.25), 0.3),
 "Timber":    (W+"D", W+"N", 1.2, (0.85, 0.72, 0.6), 0.8),
 "TimberDark":(W+"D", W+"N", 1.2, (0.45, 0.37, 0.3), 0.8),
 "Thatch":    ("/Game/assets/house/strawhut/roofGEO1_roof_LAM_MAT_0_base_color", SOIL+"N", 1.0, (1.0, 0.9, 0.7), 0.3),
 "Sack":      ("/Game/assets/Mainchar/Fabric-41_diffuse", SOIL+"N", 0.5, (1.1, 0.95, 0.75), 0.2),
 "Apricot":   ("/Game/Landscape/Textures/T_NoiseMask_RGB", SOIL+"N", 0.25, (1.6, 0.55, 0.08), 0.5),
}
for k, (b, n, tile, tint, ns) in specs.items():
    p = "/Game/HunzaValley/Materials/Kit/MI_HV_Kit_" + k
    mi = T(p) if EAL.does_asset_exist(p) else AT.create_asset("MI_HV_Kit_" + k, "/Game/HunzaValley/Materials/Kit", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mi.set_editor_property("parent", parent)
    bt, nt = T(b), T(n)
    if bt is None or nt is None: print("MISSING", k, b, n); continue
    MEL.set_material_instance_texture_parameter_value(mi, "Base", bt)
    MEL.set_material_instance_texture_parameter_value(mi, "Normal", nt)
    MEL.set_material_instance_scalar_parameter_value(mi, "Tile_m", tile)
    MEL.set_material_instance_scalar_parameter_value(mi, "NormalStrength", ns)
    MEL.set_material_instance_vector_parameter_value(mi, "Tint", unreal.LinearColor(*tint, 1))
    if k in ("Sack", "Apricot", "TimberDark"): MEL.set_material_instance_scalar_parameter_value(mi, "SnowStrength", 0.0)
    EAL.save_asset(p)
print("ok")

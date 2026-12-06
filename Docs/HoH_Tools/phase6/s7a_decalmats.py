import sys, importlib, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import matgraph; importlib.reload(matgraph); from matgraph import G
EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary; AT = unreal.AssetToolsHelpers.get_asset_tools(); T = unreal.load_asset
DD = "/Game/HunzaValley/Decals"; ST = unreal.MaterialSamplerType
FMS = "/Game/Fab/Megascans/Surfaces/Snow_Covered_Ground_sinjagua/Medium/sinjagua_tier_2/Textures/T_sinjagua_2K_"
p = DD + "/MI_HV_Decal_Frost"
if not EAL.does_asset_exist(p): EAL.duplicate_asset("/Game/HunzaEnv/Decals/MI_Hunza_Decal_Dirt", p)
mi = T(p)
MEL.set_material_instance_texture_parameter_value(mi, "BaseTex", T(FMS + "B")); MEL.set_material_instance_texture_parameter_value(mi, "NormalTex", T(FMS + "N"))
for k, v in (("Tiling", 1.5), ("Threshold", 0.42), ("Contrast", 4.0), ("Opacity", 0.8), ("Roughness", 0.45), ("NoiseTiling", 0.8)): MEL.set_material_instance_scalar_parameter_value(mi, k, v)
MEL.set_material_instance_vector_parameter_value(mi, "Tint", unreal.LinearColor(0.92, 0.95, 1.0, 1)); MEL.update_material_instance(mi); EAL.save_asset(p)
# cracks: deferred decal from the radial-crack normal map
mp = DD + "/M_HV_DecalCracks"
m = T(mp) if EAL.does_asset_exist(mp) else AT.create_asset("M_HV_DecalCracks", DD, unreal.Material, unreal.MaterialFactoryNew())
MEL.delete_all_material_expressions(m)
m.set_editor_property("material_domain", unreal.MaterialDomain.MD_DEFERRED_DECAL); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT)
g = G(m)
tex = g.n(unreal.MaterialExpressionTextureSampleParameter2D, parameter_name="CrackNormal", texture=T("/Game/ParagonSevarog/Characters/Global/FX/Textures/Decals/Cracks/T_Radial_Cracks_NRM"), sampler_type=ST.SAMPLERTYPE_NORMAL)
nb = g.mask((tex, "RGB"), b=True)
mask = g.sat(g.mul(g.sub(g.one_minus(nb), g.scalar("Crack_Threshold", 0.03)), g.scalar("Crack_Sharpness", 9.0)))
op = g.mul(mask, g.scalar("Crack_Opacity", 0.9))
MEL.connect_material_property(op[0], op[1], unreal.MaterialProperty.MP_OPACITY)
bc = g.vector("Crack_Color", (0.05, 0.045, 0.04, 1))
bc = bc if isinstance(bc, tuple) else (bc, "")
MEL.connect_material_property(bc[0], "", unreal.MaterialProperty.MP_BASE_COLOR)
MEL.connect_material_property(tex, "RGB", unreal.MaterialProperty.MP_NORMAL)
rg = g.scalar("Crack_Roughness", 0.95); rg = rg if isinstance(rg, tuple) else (rg, ""); MEL.connect_material_property(rg[0], "", unreal.MaterialProperty.MP_ROUGHNESS)
MEL.recompile_material(m); EAL.save_asset(mp)
for n, tint, opac in (("Cracks", (0.05, 0.045, 0.04, 1), 0.9), ("Cracks_Ash", (0.02, 0.02, 0.022, 1), 0.95)):
    p = DD + "/MI_HV_Decal_" + n
    mi = T(p) if EAL.does_asset_exist(p) else AT.create_asset("MI_HV_Decal_" + n, DD, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, m); MEL.set_material_instance_vector_parameter_value(mi, "Crack_Color", unreal.LinearColor(*tint)); MEL.set_material_instance_scalar_parameter_value(mi, "Crack_Opacity", opac)
    MEL.update_material_instance(mi); EAL.save_asset(p)
print("decal materials ok")

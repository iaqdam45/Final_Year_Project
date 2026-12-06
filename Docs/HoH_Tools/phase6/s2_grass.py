import sys, importlib, unreal
sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import matgraph; importlib.reload(matgraph); from matgraph import G
MEL = unreal.MaterialEditingLibrary; ST = unreal.MaterialSamplerType; T = unreal.load_asset
m = T("/Game/HunzaValley/Materials/M_HV_Landscape")
for e in list(MEL.get_material_expressions(m)):
    if e.get_class().get_name() == "MaterialExpressionLandscapeGrassOutput": MEL.delete_material_expression(m, e)
n0 = MEL.get_num_material_expressions(m); MEL.delete_unused_expressions(m); print('pruned', n0 - MEL.get_num_material_expressions(m))
g = G(m); gp = "07 Foliage (grass output)"
TOP = {}
for e in MEL.get_material_expressions(m):
    if e.get_class().get_name() == "MaterialExpressionTextureObjectParameter":
        TOP[str(e.get_editor_property("parameter_name"))] = e
wp = (g.n(unreal.MaterialExpressionWorldPosition), "XYZ")
wpm = g.div(wp, 100.0); uv = g.mask(wpm, r=True, g=True); zm = g.mask(wpm, b=True)
muv = g.div(g.add(uv, 1008.5), 2048.0)
mA = g.tex_sample(TOP["Mask_A"], "", muv[0], "", ST.SAMPLERTYPE_MASKS)
mB = g.tex_sample(TOP["Mask_B"], "", muv[0], "", ST.SAMPLERTYPE_MASKS)
mC_obj = g.texobj_param("Mask_C", T("/Game/HunzaValley/Terrain/T_HV_MaskC"), ST.SAMPLERTYPE_MASKS, gp, 0)
mC = g.tex_sample(mC_obj, "", muv[0], "", ST.SAMPLERTYPE_MASKS)
noise_obj = g.n(unreal.MaterialExpressionTextureObject, texture=T("/Game/Landscape/Textures/T_NoiseMask_RGB"), sampler_type=ST.SAMPLERTYPE_MASKS)
nz1 = g.tex_sample(noise_obj, "", g.div(uv, g.scalar("Grass_ClumpScale_m", 23.0, gp, 1))[0], "", ST.SAMPLERTYPE_MASKS)
nz2 = g.tex_sample(noise_obj, "", g.div(uv, 71.0)[0], "", ST.SAMPLERTYPE_MASKS)
nzv = g.mask((g.n(unreal.MaterialExpressionVertexNormalWS), ""), b=True)
import math
def flat(deg, w): return g.sat(g.div(g.sub(nzv, math.cos(math.radians(deg))), w))
def band(x, a0, a1, b0, b1):   # 0..1 rises a0->a1, falls b0->b1
    return g.mul(g.sat(g.div(g.sub(x, a0), a1 - a0)), g.sat(g.div(g.sub(b1, x), b1 - b0)))
excl = g.mul(g.mul(g.one_minus((mC, "R")), g.one_minus(g.sat(g.mul((mA, "R"), 2.5)))), g.one_minus((mA, "B")))
hstart = g.scalar("Grass_FadeStart_m", 135.0, gp, 2); hend = g.scalar("Grass_FadeEnd_m", 215.0, gp, 3)
hfade = g.sat(g.div(g.sub(hend, zm), g.sub(hend, hstart)))
nodark = g.one_minus((mB, "B")); nosnow = g.one_minus(g.mul((mB, "G"), 0.8))
settled = g.lerp(1.0, g.scalar("Grass_SettledDensity", 0.35, gp, 4), (mC, "G"))
clump = g.sat(g.mul(g.sub(g.add(g.mul((nz1, "R"), 0.7), g.mul((nz2, "G"), 0.5)), 0.2), 2.4))
common = g.mul(g.mul(g.mul(excl, nodark), g.mul(nosnow, hfade)), settled)
dry_w = g.mul(g.mul(g.mul(common, flat(34.0, 0.12)), g.mul(clump, g.lerp(1.0, 0.55, (mA, "G")))), g.scalar("Grass_DryDensity", 1.0, gp, 5))
green_w = g.mul(g.mul(g.mul(common, (mB, "R")), flat(30.0, 0.1)), g.scalar("Grass_GreenDensity", 1.0, gp, 6))
scr = g.sat(g.add(g.mul((mA, "A"), 1.3), g.mul(band(g.one_minus(nzv), 0.06, 0.12, 0.30, 0.42), 0.8)))
stone_w = g.mul(g.mul(g.mul(excl, scr), g.add(0.35, g.mul((nz2, "B"), 0.9))), g.scalar("Grass_StoneDensity", 1.0, gp, 7))
edge_w = g.mul(g.mul(g.mul((mC, "B"), g.one_minus((mC, "R"))), g.mul(flat(30.0, 0.1), g.mul(nodark, hfade))), g.scalar("Grass_PathEdgeDensity", 0.8, gp, 8))
gout = g.n(unreal.MaterialExpressionLandscapeGrassOutput); gis = []
for nm in ("DryTufts", "GreenGrass", "SmallStones", "PathClutter"):
    gi = unreal.GrassInput(); gi.set_editor_property("name", nm); gi.set_editor_property("grass_type", T("/Game/HunzaValley/Foliage/LGT_HV_" + nm)); gis.append(gi)
gout.set_editor_property("grass_types", gis)
g.c(*dry_w, gout, "DryTufts"); g.c(*green_w, gout, "GreenGrass"); g.c(*stone_w, gout, "SmallStones"); g.c(*edge_w, gout, "PathClutter")
MEL.recompile_material(m)
print("nodes", MEL.get_num_material_expressions(m), "saved", unreal.EditorAssetLibrary.save_asset("/Game/HunzaValley/Materials/M_HV_Landscape", only_if_is_dirty=False))

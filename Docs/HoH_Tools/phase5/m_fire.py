import sys, importlib, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import matgraph; importlib.reload(matgraph); from matgraph import G
MEL = unreal.MaterialEditingLibrary; AT = unreal.AssetToolsHelpers.get_asset_tools(); EAL = unreal.EditorAssetLibrary
ST = unreal.MaterialSamplerType; MP = unreal.MaterialProperty; T = unreal.load_asset
def newmat(name):
    P = "/Game/HunzaValley/Materials/FX/" + name
    m = T(P) if EAL.does_asset_exist(P) else AT.create_asset(name, "/Game/HunzaValley/Materials/FX", unreal.Material, unreal.MaterialFactoryNew())
    for e in list(MEL.get_material_expressions(m)): MEL.delete_material_expression(m, e)
    return m, P
# ---- flame card
m, P = newmat("M_HV_Fire")
m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE)
m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m.set_editor_property("two_sided", True)
g = G(m)
uv = (g.n(unreal.MaterialExpressionTextureCoordinate), ""); tm = (g.n(unreal.MaterialExpressionTime), "")
u = g.mask(uv, r=True); v = g.mask(uv, g=True)
hgt = g.one_minus(v) if False else v                       # v: 0 at top edge .. 1 at bottom edge of the card
up = g.one_minus(hgt)                                       # 0 bottom .. 1 top
noise = T("/Game/Landscape/Textures/T_NoiseMask_RGB")
no = g.n(unreal.MaterialExpressionTextureObject, texture=noise)
spd = g.scalar("Speed", 0.9, "Fire", 0)
uvA = g.append(g.mul(u, 0.7), g.add(g.mul(v, 0.6), g.mul(tm, spd)))
uvB = g.append(g.add(g.mul(u, 1.3), 0.31), g.add(g.mul(v, 1.1), g.mul(tm, g.mul(spd, 1.7))))
nA = g.tex_sample(no, "", uvA[0], uvA[1], ST.SAMPLERTYPE_COLOR); nB = g.tex_sample(no, "", uvB[0], uvB[1], ST.SAMPLERTYPE_COLOR)
n = g.mul((nA, "R"), g.add((nB, "G"), 0.4))
width = g.sub(1.0, g.mul(up, 0.85))
hx = g.div(g.absn(g.mul(g.sub(u, 0.5), 2.0)), width)
shape = g.mul(g.sat(g.one_minus(hx)), g.sat(g.sub(1.0, g.power(up, 1.4))))
shape = g.mul(shape, g.sat(g.mul(hgt, 6.0)))               # fade the very bottom edge
flame = g.sat(g.mul(g.sub(g.mul(shape, g.add(n, 0.35)), 0.18), 2.5))
col = g.lerp((g.const3(1.0, 0.28, 0.04), ""), (g.const3(1.0, 0.75, 0.3), ""), g.sat(g.mul(flame, 1.3)))
em = g.mul(g.mul(col, flame), g.scalar("Intensity", 2500.0, "Fire", 1))
MEL.connect_material_property(em[0], em[1], MP.MP_EMISSIVE_COLOR)
MEL.recompile_material(m); EAL.save_asset(P); print("fire", g.errors)
# ---- flicker light function
m, P = newmat("M_HV_FireFlicker")
m.set_editor_property("material_domain", unreal.MaterialDomain.MD_LIGHT_FUNCTION)
g = G(m); tm = (g.n(unreal.MaterialExpressionTime), "")
s1 = g.un(unreal.MaterialExpressionSine, g.mul(tm, 11.0), period=6.2831853)
s2 = g.un(unreal.MaterialExpressionSine, g.add(g.mul(tm, 7.3), 1.3), period=6.2831853)
s3 = g.un(unreal.MaterialExpressionSine, g.add(g.mul(tm, 23.0), 0.4), period=6.2831853)
fl = g.add(0.78, g.add(g.mul(g.mul(s1, s2), 0.16), g.mul(s3, 0.06)))
MEL.connect_material_property(fl[0], fl[1], MP.MP_EMISSIVE_COLOR)
MEL.recompile_material(m); EAL.save_asset(P); print("flicker", g.errors)

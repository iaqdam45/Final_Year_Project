import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
hv.clear("TWall_"); hv.clear("Channel_")
EAL = unreal.EditorAssetLibrary; M = unreal.MaterialEditingLibrary
# channel water MI (child of the glacial river, calmer, little foam)
p = "/Game/HunzaValley/Materials/MI_HV_ChannelWater"
mi = unreal.load_asset(p) if EAL.does_asset_exist(p) else unreal.AssetToolsHelpers.get_asset_tools().create_asset("MI_HV_ChannelWater", "/Game/HunzaValley/Materials", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
mi.set_editor_property("parent", unreal.load_asset("/Game/HunzaValley/Materials/MI_HV_GlacialRiver"))
for k, v in (("Foam_Everywhere", 0.05), ("Foam_EdgeWidth_m", 0.01), ("Normal_TileA_m", 0.8), ("Normal_TileB_m", 2.0), ("Flow_Speed_mps", 0.8)):
    M.set_material_instance_scalar_parameter_value(mi, k, v)
M.update_material_instance(mi); EAL.save_asset(p)
R = random.Random(3)
# ---- dry-stone retaining walls on terrace risers
TER = [(-300, 345), (55, 345), (40, 440), (-150, 455), (-320, 470)]
def inside(x, y):
    c = False; n = len(TER)
    for i in range(n):
        (x1, y1), (x2, y2) = TER[i], TER[(i+1) % n]
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1) + x1: c = not c
    return c
f = kit.Frame(0, 0, 0, 0, "Env/Village/Terraces", "TWall"); nw = 0
x = -317.5
while x < 55:
    y = 347.0; prev = hv.ground(x, y)
    while y < 472:
        y2 = y + 0.75; h2 = hv.ground(x, y2)
        if prev - h2 > 0.55 and inside(x, y2):                  # steep drop = riser
            ya, yb = y, y2; ha = prev
            while True:                                          # walk to the bottom of the riser
                y3 = yb + 0.5; h3 = hv.ground(x, y3)
                if hv.ground(x, yb) - h3 < 0.25 or y3 > 475: break
                yb = y3
            hb = hv.ground(x, yb); ym = (ya + yb) / 2
            gx = hv.ground(x + 1.5, ym) - hv.ground(x - 1.5, ym)
            yaw = math.degrees(math.atan2(-gx, 3.0 * 1.0)) if False else math.degrees(math.atan2(gx, 3.0))
            if vdata.path_clear(x, yb, 0) > 0.5 and ha - hb > 0.8:
                f.box(x, yb - 0.2, hb - 0.5, ha + R.uniform(0.25, 0.45), 2.75, 0.7, "StoneGrey", yaw=yaw); nw += 1
            y = yb; prev = hv.ground(x, y); continue
        y = y2; prev = h2
    x += 2.5
# ---- irrigation channels
def channel(label, pts, step=2.5):
    cf = kit.Frame(0, 0, 0, 0, "Env/Village/Irrigation", label); k = 0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L; t = 0
        yaw = math.degrees(math.atan2(uy, ux))
        while t < L:
            s = min(step, L - t); cx, cy = a[0] + ux*(t + s/2), a[1] + uy*(t + s/2)
            if vdata.path_clear(cx, cy, 0) < -0.2 and label != "Channel_Street": t += s; continue   # culvert under paths
            g0, g1 = hv.ground(a[0] + ux*t, a[1] + uy*t), hv.ground(a[0] + ux*(t+s), a[1] + uy*(t+s)); gm = hv.ground(cx, cy)
            pitch = math.degrees(math.atan2(g1 - g0, s))
            w = cf.box(cx, cy, gm - 0.14, gm - 0.06, s + 0.05, 0.5, "/Game/HunzaValley/Materials/MI_HV_ChannelWater", yaw=yaw, pitch=-pitch, col=False)
            cf.box(cx, cy, gm - 0.5, gm - 0.14, s + 0.05, 0.5, "StoneDark", yaw=yaw, pitch=-pitch, col=False)
            for sd in (-1, 1):
                cf.box(cx - uy*sd*0.38, cy + ux*sd*0.38, gm - 0.5, gm + 0.12, s + 0.05, 0.26, "StoneGrey", yaw=yaw, pitch=-pitch)
            k += 1; t += s
    return k
c1 = channel("Channel_TerraceTop", [(-300, 343.5), (-150, 342.5), (40, 341.5)])
c2 = channel("Channel_Fields", [(-150, 345), (-152, 400), (-148, 462)])
c3 = channel("Channel_Street", [(-55 + 0, 155.5 + 2.6), (20 + 0.6, 140 + 2.6), (100, 123.5 + 2.6)])
print("terrace walls", nw, "channels", c1, c2, c3, "saved", hv.save())

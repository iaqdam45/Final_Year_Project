import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit
EAS = hv.EAS; R = random.Random(15)
hv.clear("Gate_Pave")
GX, GY, YAW = 755.0, -434.0, -73.0; GZ = hv.ground(GX, GY)
blocks = []
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith(("SM_GatePedestal_", "Rune_JumpStep_", "Rune_CrouchOverhang_", "Gate_PedestalBase", "Gate_Frame")):
        o, e = a.get_actor_bounds(False); blocks.append((o.x/100, o.y/100, max(e.x, e.y)/100 + 0.4))
P0 = kit.Frame(GX, GY, GZ, YAW, "Env/Gate/Plaza", "Gate_Pave"); nt = 0
for ix in range(-14, -1):
    for iy in range(-8, 9):
        if R.random() < 0.14: continue
        x, y = ix*2.1 + R.uniform(-0.1, 0.1), iy*2.1 + R.uniform(-0.1, 0.1); wx, wy = P0.w(x, y); g = hv.ground(wx, wy)
        if abs(g - 104.0) > 0.3 or any(math.hypot(wx - bx, wy - by) < br for bx, by, br in blocks): continue
        P0.box(x, y, g - GZ - 0.06, g - GZ + R.uniform(0.0, 0.04), 2.0, 2.0, R.choice(["Stone_grey", "Stone_grey", "Stone_dark"]), yaw=R.uniform(-3, 3), col=False); nt += 1
print("paving", nt, "saved", hv.save())

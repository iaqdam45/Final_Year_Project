import sys, math, random, importlib, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, vdata, wild
for m in (hv, vdata, wild): importlib.reload(m)
exec(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4/fp_inc.py").read().replace("LOGS = {}", ""))
hv.clear("Forest_ClearingTree")
R = random.Random(77); sx, sy = 94, -371
PINE = "/Game/DZ_Assets/DZ_Trees/Meshes/Pine/SM_Pine_1"
PM = [None if str(s.material_slot_name) == "Trunk_1" else wild.find_mi("MI_HZF_Pine_" + str(s.material_slot_name), "/Game/HunzaEnv") for s in unreal.load_asset(PINE).static_materials]
n = 0
for i in range(40):
    ang = i * 9 + R.uniform(-3, 3); r = R.uniform(13, 20)
    x, y = sx + r*math.cos(math.radians(ang)), sy + r*math.sin(math.radians(ang))
    if pdist(x, y)[0] < 4.0 or wild.slope(x, y) > 48: continue
    g = hv.gmin(x, y, 0.6)
    hv.spawn(PINE, "Forest_ClearingTree%02d" % n, "Env/Forest/Clearing", x, y, g - 0.5, yaw=R.uniform(0, 360), scale=(R.uniform(0.6, 0.95),)*3, mats=PM); n += 1
print("added", n, "save", hv.save())

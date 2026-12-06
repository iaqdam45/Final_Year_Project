import sys, importlib, math, random, json; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
exec(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/v1c_infill.py").read().split("# 1) annex")[0].replace('hv.clear("Annex_"); hv.clear("HouseX_"); hv.clear("CWall_")', 'hv.clear("HouseR_")'))
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
R = random.Random(99); n = 0
st = [h for h in H if h["label"] in ["House_%02d" % i for i in range(1, 11)]]
for h in st:
    r = math.radians(h["yaw"]); ny = (-math.sin(r), math.cos(r)); side = -h["ds"]
    for back in (20, 30):
        x = h["x"] + ny[0]*side*back + R.uniform(-6, 6); y = h["y"] + ny[1]*side*back + R.uniform(-3, 3)
        w, d = R.choice([(7, 6), (8, 6.5), (7.5, 6), (9, 7)])
        if free(x, y, 0.5*math.hypot(w, d), 2.5):
            small_house("HouseR_%02d" % n, x, y, w, d, 2 if R.random() < 0.35 else 1, 700 + n, "Env/Village/Houses/HouseR_%02d" % n); n += 1
            break
print("row-2 houses", n)
json.dump(foot, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json", "w"))
print("saved", hv.save())

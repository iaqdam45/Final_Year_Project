import sys, importlib, math, random, json; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
hv.clear("Annex_"); hv.clear("HouseX_"); hv.clear("CWall_")
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
foot = [(h["x"], h["y"], 0.5*math.hypot(h["w"], h["d"]) + 1.0) for h in H]
R = random.Random(7)
def free(x, y, r, pad=1.5):
    if vdata.path_clear(x, y, 0) < r + pad: return False
    return all(math.hypot(x-a, y-b) > r + c + 1.0 for a, b, c in foot)
def small_house(label, x, y, w, d, storeys, seed, folder):
    dist, q, pn, _ = vdata.nearest_path(x, y)
    yaw = math.degrees(math.atan2(q[1]-y, q[0]-x)) - 90      # local +y faces the path
    f0 = kit.Frame(x, y, 0, yaw, folder, label)
    gs = [hv.ground(*f0.w(a*w*0.42, b*d*0.42)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    floor = max(gs) + 0.05
    f = kit.Frame(x, y, floor, yaw, folder, label)
    RR = random.Random(seed)
    kit.house(f, w, d, storeys, wall=RR.choice(["StoneWarm", "StoneGrey", "MudLight"]), upper="MudLight", roof="Mud",
              door_x=RR.uniform(-w*0.15, w*0.15), door_side=1, seed=seed, lantern=RR.random() < 0.5,
              apricots=RR.random() < 0.4, base=min(gs) - floor - 1.2)
    rise = floor + 0.2 - hv.ground(*f.w(0, d/2 + 0.9))
    if rise > 0.25:
        n = int(math.ceil(rise / 0.2))
        for i in range(min(n, 12)):
            f.box(0, d/2 + 0.45 + (n-1-i)*0.4, -rise - 0.6, 0.2 - rise + (i+1)*rise/n, 2.2, 0.4, "StoneDark")
    foot.append((x, y, 0.5*math.hypot(w, d) + 1.0))
# 1) annex sheds between street houses (same side), set back behind the compound wall
added = 0
st = [h for h in H if h["label"] in ["House_%02d" % i for i in range(1, 11)]]
for side in (1, -1):
    row = sorted([h for h in st if h["ds"] == side], key=lambda h: h["x"])
    for a, b in zip(row, row[1:]):
        mx, my = (a["x"]+b["x"])/2, (a["y"]+b["y"])/2
        if free(mx, my, 3.4, 0.5):
            small_house("Annex_%02d" % added, mx, my, 5.5, 4.5, 1, 300+added, "Env/Village/Annexes"); added += 1
# 2) extra houses around the square and along the side lanes
cands = []
for ang in range(0, 360, 24):
    for r in (30, 38):
        cands.append((-80 + r*math.cos(math.radians(ang)), 160 + r*math.sin(math.radians(ang))))
for pn in ("side_SW", "trail_in", "north", "warehouse", "entr_ctr"):
    pts = vdata.PATHS[pn]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L
        t = 18.0
        while t < L - 6:
            for s in (1, -1):
                cands.append((a[0] + ux*t - uy*s*10.5, a[1] + uy*t + ux*s*10.5))
            t += 15.0
R.shuffle(cands); nx = 0
for x, y in cands:
    if nx >= 10: break
    if math.hypot(x - (-228), y - 55) < 30 or math.hypot(x+170, y+92) < 35: continue    # keep warehouse/fort surroundings clear
    w, d = R.choice([(7, 6), (8, 6.5), (9, 7), (6.5, 6)])
    if free(x, y, 0.5*math.hypot(w, d), 2.0):
        st2 = 2 if R.random() < 0.3 else 1
        small_house("HouseX_%02d" % nx, x, y, w, d, st2, 500+nx, "Env/Village/Houses/HouseX_%02d" % nx); nx += 1
print("annex", added, "extra houses", nx)
json.dump(foot, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json", "w"))
print("saved", hv.save())

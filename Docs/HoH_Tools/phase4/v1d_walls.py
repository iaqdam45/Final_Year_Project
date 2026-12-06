import sys, importlib, math, random, json; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
hv.clear("CWall_")
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
doors = [tuple(h["door"]) for h in H] + [(x, y) for x, y, r in foot]
R = random.Random(11); n = 0
f = kit.Frame(0, 0, 0, 0, "Env/Village/Walls", "CWall")
for pn, off in (("street_E", 3.7), ("side_SW", 2.6), ("trail_in", 2.8), ("north", 2.8), ("entr_ctr", 3.3)):
    pts = vdata.PATHS[pn]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L
        yaw = math.degrees(math.atan2(uy, ux))
        for s in (1, -1):
            t = 0.0; seg = 2.5
            while t < L:
                cx, cy = a[0] + ux*(t+seg/2) - uy*s*off, a[1] + uy*(t+seg/2) + ux*s*off
                t += seg
                if math.hypot(cx+80, cy-160) < 23: continue                       # village square stays open
                if math.hypot(cx-112, cy-118) < 7 or math.hypot(cx-0, cy-330) < 8: continue  # east gate / entrance
                if vdata.path_clear(cx, cy, 0) < 0.2: continue                     # never on another path
                if any(math.hypot(cx-x, cy-y) < r - 0.3 for x, y, r in foot): continue  # inside a building
                gate = False
                for dx, dy in doors:                                               # gap where a door faces the lane
                    tt = (dx-a[0])*ux + (dy-a[1])*uy
                    perp = abs(-(dx-a[0])*uy + (dy-a[1])*ux)
                    if abs(tt - (t - seg/2)) < 2.2 and perp < 16: gate = True
                if gate or R.random() < 0.06: continue                            # gates + a few alleys
                h = R.uniform(1.1, 1.6); g = hv.ground(cx, cy)
                f.box(cx, cy, g - 0.5, g + h, seg + 0.05, 0.6, "StoneGrey", yaw=yaw + R.uniform(-2, 2)); n += 1
print("wall segments", n, "saved", hv.save())

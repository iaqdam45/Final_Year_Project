import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
EAS = hv.EAS
hv.clear("VProp_Wood")
foot = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/foot.json"))
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
R = random.Random(8)
acts = list(EAS.get_all_level_actors())
if False:
  pass
# trees too close to the warehouse breach / doors get removed
for a in []:
    l = a.get_actor_label()
    if l.startswith(("Poplar_", "YardTree_")):
        p = a.get_actor_location()
        if min(math.hypot(p.x/100 - bx, p.y/100 - by) for bx, by in ((-225.1, 66.1), (-237.5, 65.9), (-228, 55))) < 6.5: EAS.destroy_actor(a); print("removed", l)
def spot(h, side_off):
    r = math.radians(h["yaw"]); ex = (math.cos(r), math.sin(r))
    s = R.choice((-1, 1)); x = h["x"] + ex[0]*s*(h["w"]/2 + side_off); y = h["y"] + ex[1]*s*(h["w"]/2 + side_off)
    return x, y
def ok(x, y, r): return vdata.path_clear(x, y, 0) > r and all(math.hypot(x-a, y-b) > c - 0.6 for a, b, c in foot[:60] if (a, b) != (x, y))
n = {"wood": 0, "hay": 0, "cart": 0}
for h in H:
    if h["label"] in ("House_10", "House_13"): continue
    # firewood stack against the side wall
    x, y = spot(h, 0.9)
    if vdata.path_clear(x, y, 0) > 1.5 and all(math.hypot(x-a, y-b) > c - 1.0 for a, b, c in foot[:60] if math.hypot(a-h['x'], b-h['y']) > 1):
        f = kit.Frame(x, y, hv.ground(x, y), h["yaw"] + 90, "Env/Village/Props", "VProp_Wood%02d" % n["wood"])
        rows = R.randint(3, 5)
        for rz in range(rows):
            for k in range(6 - (rz % 2)):
                f.cyl(-1.25 + k*0.5 + (rz % 2)*0.25, 0, 0.0 + rz*0.42, 1.6 + rz*0.42 - 0.0, 0.45, "Timber", pitch=90, col=False) if False else \
                f.box(-1.25 + k*0.5 + (rz % 2)*0.25, 0, rz*0.42 - 0.05, rz*0.42 + 0.4, 0.42, 1.6, "TimberDark" if (k+rz) % 3 == 0 else "Timber", col=False)
        f.box(0, 0, -0.1, rows*0.42, 3.0, 1.6, "Timber", col=True).set_actor_hidden_in_game(True)
        n["wood"] += 1
print(n)
print("saved", hv.save())

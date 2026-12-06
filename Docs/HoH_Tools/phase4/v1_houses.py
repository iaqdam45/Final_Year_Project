import sys, importlib, math, random; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit, vdata
for m in (hv, kit, vdata): importlib.reload(m)
EAS = hv.EAS
hv.clear("House_"); hv.clear("KarimHouse")
print("g", hv.ground(-80,160), hv.ground(-114,108))
G = vdata.B["groups"]; I = {it["label"]: it for it in vdata.B["items"]}
SQ = (-80, 160)
def build(name, label, w, d, storeys, seed, broken=0, balcony=False, folder="Env/Village/Houses"):
    g = G[name]; x, y, yaw = g["x"], g["y"], g["yaw"]
    dist, q, pn, _ = vdata.nearest_path(x, y)
    vx, vy = q[0]-x, q[1]-y
    r = math.radians(yaw); lx = vx*math.cos(r) + vy*math.sin(r); ly = -vx*math.sin(r) + vy*math.cos(r)
    if abs(lx) > abs(ly):
        yaw += 90; w, d = d, w; r = math.radians(yaw); ly = -vx*math.sin(r) + vy*math.cos(r)
    ds = 1 if ly > 0 else -1
    R = random.Random(seed)
    f0 = kit.Frame(x, y, 0, yaw, folder + "/" + label, label)
    pts = [f0.w(a*w*0.42, b*d*0.42) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    gs = [hv.ground(*p) for p in pts]
    floor = max(gs) + 0.05
    f = kit.Frame(x, y, floor, yaw, folder + "/" + label, label)
    wall = R.choice(["StoneWarm", "StoneGrey", "StoneWarm", "MudLight"])
    upper = R.choice(["MudLight", "MudLight", "Mud"]) if wall != "MudLight" else "MudLight"
    dx = R.uniform(-w*0.18, w*0.18)
    kit.house(f, w, d, storeys, wall=wall, upper=upper, roof="Mud", door_x=dx, door_side=ds, seed=seed,
              lantern=R.random() < 0.7, balcony=balcony, apricots=(R.random() < 0.45 and not broken),
              base=min(gs) - floor - 1.2, broken=broken)
    # steps up to the door if the floor sits above the outside ground
    fx, fy = f.w(dx, ds*(d/2 + 0.9)); gd = hv.ground(fx, fy); rise = floor + 0.2 - gd
    if rise > 0.25:
        n = int(math.ceil(rise / 0.2))
        for i in range(min(n, 12)):
            top = 0.2 - rise + (i+1)*rise/n
            f.box(dx, ds*(d/2 + 0.25 + (n-1-i)*0.4 + 0.2), gd - floor - 0.6, top, 2.2, 0.4, "StoneDark")
    return dict(label=label, x=x, y=y, yaw=yaw, floor=floor, door=f.w(dx, ds*(d/2+1.2)), w=w, d=d, ds=ds)
out = []
spec = {"BO_House_10": 1, "BO_House_13": 1}
for i in range(1, 14):
    n = "BO_House_%02d" % i; it = I[n]
    out.append(build(n, "House_%02d" % i, it["sx"], it["sy"], 2 if it["sz"] >= 6.5 else 1, 100 + i, broken=spec.get(n, 0)))
it = I["BO_House_SideStreet"]; out.append(build("BO_House_SideStreet", "House_SideStreet", it["sx"], it["sy"], 2, 77))
it = I["BO_KarimHouse"]; out.append(build("BO_KarimHouse", "KarimHouse", 14, 12, 2, 5, balcony=True))
for o in out: print(o["label"], round(o["floor"], 1), "door", [round(v, 1) for v in o["door"]], "side", o["ds"])
import json; json.dump(out, open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json", "w"))
for a in []:
    l = a.get_actor_label()
    if l.startswith("BO_House_") or l == "BO_KarimHouse": EAS.destroy_actor(a)
print("saved", hv.save())

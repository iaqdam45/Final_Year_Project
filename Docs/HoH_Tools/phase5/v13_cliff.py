import sys, importlib, math, random, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, wild
for m in (hv, wild): importlib.reload(m)
EAS = hv.EAS; CD = "Env/CliffPath"
hv.clear("Cliff_")
R = random.Random(21)
RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"; RM = "/Game/HunzaEnv/Materials/MI_Hunza_Rock_"
def place(path, label, folder, x, y, z, yaw, scale, mats=None, col=True, pitch=0, roll=0):
    b = unreal.load_asset(path).get_bounding_box(); cx, cy = (b.min.x+b.max.x)/200*scale[0], (b.min.y+b.max.y)/200*scale[1]
    dx, dy = hv.rot(cx, cy, yaw)
    return hv.spawn(path, label, folder, x-dx, y-dy, z, yaw=yaw, scale=scale, mats=mats, collide=col, pitch=pitch, roll=roll)
L = json.load(open(r"C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/layout.json"))
pts = L["paths"]["cliff"]
S = []
for a, b in zip(pts, pts[1:]):
    n = max(1, int(math.dist(a, b))); ux, uy = (b[0]-a[0])/math.dist(a, b), (b[1]-a[1])/math.dist(a, b)
    for i in range(n): S.append((a[0] + ux*i, a[1] + uy*i, ux, uy))
# ---- crumbling pieces -> rock slabs (same actors)
slab = unreal.load_asset(RK + "yh4kdib"); sb = slab.get_bounding_box()
for a in EAS.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith("CrumblingLedge_Piece_"):
        p = a.get_actor_location(); yaw = a.get_actor_rotation().yaw; s = a.get_actor_scale3d()
        if a.static_mesh_component.static_mesh.get_name() == "Cube":
            sc = (s.x*100/(sb.max.x - sb.min.x), s.y*100/(sb.max.y - sb.min.y), s.z*100/(sb.max.z - sb.min.z))
            smc = a.static_mesh_component; smc.set_static_mesh(slab); smc.set_material(0, unreal.load_asset(RM + "yh4kdib"))
            a.set_actor_scale3d(unreal.Vector(*sc))
            cx, cy = (sb.min.x + sb.max.x)/2*sc[0], (sb.min.y + sb.max.y)/2*sc[1]; dx, dy = hv.rot(cx, cy, yaw)
            a.set_actor_location(unreal.Vector(p.x - dx, p.y - dy, p.z - s.z*50 - sb.min.z*sc[2]), False, False)
            a.set_actor_rotation(unreal.Rotator(roll=R.uniform(-1.5, 1.5), pitch=R.uniform(-1.5, 1.5), yaw=yaw), False)
        print(l, a.static_mesh_component.static_mesh.get_name(), a.get_actor_location().z/100)
# ---- inner-wall outcrops + overhangs, base scree
crumb = lambda x: 384 <= x <= 410
ni = no = nb = 0
for i in range(8, len(S) - 8, 1):
    x, y, ux, uy = S[i]; nx, ny = -uy, ux; gz = hv.ground(x, y)
    if i % 5 == R.randint(0, 4):                                    # outcrops set into the wall face, 2.5-9 m up
        h = R.uniform(2.5, 9.0); d = -1.0
        while d > -14 and hv.ground(x + nx*d, y + ny*d) < gz + h: d -= 0.5
        if d > -14:
            s_ = R.uniform(0.8, 1.8); wx, wy = x + nx*(d + 0.35*s_), y + ny*(d + 0.35*s_)
            place(RK + "yickafjr", "Cliff_Wall%03d" % ni, CD + "/Wall", wx, wy, gz + h - 1.1*s_, math.degrees(math.atan2(uy, ux)) + R.uniform(-15, 15),
                  (s_, s_*0.9, s_*R.uniform(0.8, 1.3)), mats=[RM + "yickafjr"], pitch=R.uniform(-10, 10), roll=R.uniform(-15, 5), col=False); ni += 1
    if i % 2 == 0 and i > 35 and not crumb(x) and R.random() < 0.6:  # outer cliff cladding below the lip, irregular
        s_ = R.uniform(0.9, 2.8); d = R.uniform(2.3, 5.5); wx, wy = x + nx*d + ux*R.uniform(-1, 1), y + ny*d + uy*R.uniform(-1, 1)
        top = min(gz - 0.5, hv.ground(wx, wy) + 0.4*s_) - R.uniform(0, 3.0)
        place(RK + "yickafjr", "Cliff_Face%03d" % nb, CD + "/Face", wx, wy, top - 2.2*s_*1.3, math.degrees(math.atan2(uy, ux)) + R.uniform(-12, 12),
              (s_, s_*R.uniform(0.7, 1.1), s_*R.uniform(0.9, 1.6)), mats=[RM + R.choice(["yickafjr", "yickafjr", "yidvbd0"])], roll=R.uniform(-4, 20), pitch=R.uniform(-12, 12), col=False); nb += 1
    if i % 37 == 20 and not crumb(x) and i > 40:
        wx, wy = x + nx*-2.6, y + ny*-2.6
        place(RK + "yh4kdib", "Cliff_Overhang%02d" % no, CD + "/Wall", wx, wy, gz + 3.3, math.degrees(math.atan2(uy, ux)) + R.uniform(-10, 10),
              (1.4, 0.9, 2.2), mats=[RM + "yh4kdib"], roll=R.uniform(4, 9)); no += 1
    if i % 4 == 0 and i > 40:
        d = R.uniform(9, 20); wx, wy = x + nx*d + ux*R.uniform(-2, 2), y + ny*d + uy*R.uniform(-2, 2)
        if hv.ground(wx, wy) < gz - 6:
            wild.rock(R, "Cliff_Scree%04d" % i, CD + "/Scree", wx, wy, R.uniform(0.4, 1.1), sink=0.35, col=False, tilt=25)
print("wall", ni, "overhang", no, "face", nb)
# ---- rockfall spot
locs = {a.get_actor_label(): a for a in EAS.get_all_level_actors() if a.get_actor_label() in ("LOC_Rockfall", "LOC_CrumblingSection", "LOC_CliffPathStart")}
p = locs["LOC_Rockfall"].get_actor_location(); rx, ry = p.x/100, p.y/100
i = min(range(len(S)), key=lambda k: math.hypot(S[k][0]-rx, S[k][1]-ry)); x, y, ux, uy = S[i]; nx, ny = -uy, ux
nr = 0
for k in range(14):                                                   # loose boulders + fresh scree on the slope above
    d = -R.uniform(4, 16); t = R.uniform(-7, 7); wx, wy = x + nx*d + ux*t, y + ny*d + uy*t
    wild.rock(R, "Cliff_Rockfall_Above%02d" % nr, CD + "/Rockfall", wx, wy, R.uniform(0.6, 1.6), which=R.choice([4, 5]), sink=0.15, tilt=20); nr += 1
for k in range(2):                                                    # two big perched boulders
    d = -R.uniform(7, 11); t = (-3, 4)[k]; wx, wy = x + nx*d + ux*t, y + ny*d + uy*t
    wild.rock(R, "Cliff_Rockfall_Perched%d" % k, CD + "/Rockfall", wx, wy, 2.2, which=4, sink=0.1, tilt=6)
for k in range(8):                                                    # rubble at the wall foot (small, no collision, off the walk line)
    t = R.uniform(-6, 6); wx, wy = x + nx*-1.1 + ux*t, y + ny*-1.1 + uy*t
    wild.rock(R, "Cliff_Rockfall_Rubble%02d" % k, CD + "/Rockfall", wx, wy, R.uniform(0.15, 0.3), which=R.choice([4, 5]), sink=0.05, col=False)
for k in range(6):                                                    # rocks that already went over the edge
    d = R.uniform(9, 17); t = R.uniform(-6, 6); wx, wy = x + nx*d + ux*t, y + ny*d + uy*t
    wild.rock(R, "Cliff_Rockfall_Below%02d" % k, CD + "/Rockfall", wx, wy, R.uniform(0.9, 1.8), which=R.choice([4, 5]), sink=0.2, col=False)
locs["LOC_Rockfall"].set_actor_location(unreal.Vector(x*100, y*100, (hv.ground(x, y) + 0.1)*100), False, False)
for n in ("LOC_CliffPathStart",):
    q = locs[n].get_actor_location(); locs[n].set_actor_location(unreal.Vector(q.x, q.y, (hv.ground(q.x/100, q.y/100) + 0.1)*100), False, False)
print("saved", hv.save())

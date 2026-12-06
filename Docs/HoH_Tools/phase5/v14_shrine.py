import sys, importlib, math, random, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv, kit, wild
for m in (hv, kit, wild): importlib.reload(m)
EAS = hv.EAS
hv.clear("Shrine_"); hv.clear("BO_Shrine")
R = random.Random(9)
CX, CY, YAW = 560.0, 50.0, 60.0; FF = hv.ground(CX, CY)
F = kit.Frame(CX, CY, FF, YAW, "Env/Shrine/Platform", "Shrine_P")
SPH = unreal.load_asset("/Engine/BasicShapes/Sphere")
G, D, Wm = "Stone_grey", "Stone_dark", "Stone_warm"
# platform: 2 tiers + steps on the arrival side (+y)
F.box(0, 0, -8.0, 0.4, 16, 16, D); F.box(0, 0, 0.4, 0.8, 12, 12, G)
for k in range(2):                                      # carved border bands
    for sy in (-1, 1): F.box(0, sy*(8.0 - 0.02), 0.1 + k*0.12, 0.16 + k*0.12, 16.1, 0.06, Wm, col=False)
    for sx in (-1, 1): F.box(sx*(8.0 - 0.02), 0, 0.1 + k*0.12, 0.16 + k*0.12, 0.06, 16.1, Wm, col=False)
F.box(0, 8.3, -4.0, 0.2, 4.0, 0.6, G); F.box(0, 6.3, 0.2, 0.6, 3.0, 0.6, G)          # steps
# pillar ring r 5.2: gaps at local 0 (vista) and 90 (entrance); pairs either side carry lintels
P = kit.Frame(CX, CY, FF + 0.8, YAW, "Env/Shrine/Pillars", "Shrine_C")
CYL = kit.CYL
def pillar(ang, h, broken):
    x, y = 5.2*math.cos(math.radians(ang)), 5.2*math.sin(math.radians(ang))
    P.box(x, y, 0, 0.45, 1.1, 1.1, D, yaw=ang); P.box(x, y, 0.45, 0.6, 0.95, 0.95, Wm, yaw=ang)          # base + carved ring
    P.cyl(x, y, 0.6, 0.6 + h, 0.78, G)
    for k in range(int(h/1.2)): P.cyl(x, y, 0.6 + (k+1)*1.2 - 0.06, 0.6 + (k+1)*1.2, 0.84, Wm, col=False)   # drum joints
    if broken:
        P.box(x, y, 0.6 + h - 0.05, 0.6 + h + 0.25, 0.7, 0.6, G, yaw=R.uniform(0, 90), pitch=R.uniform(8, 18), roll=R.uniform(-15, 15), col=False)
        # toppled drums lying outward
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        for k in range(R.randint(1, 2)):
            d = 1.6 + k*1.3; a = P.cyl(x + dx*d, y + dy*d, 0.39, 0.39 + 1.1, 0.78, G)
            a.set_actor_rotation(unreal.Rotator(roll=0, pitch=90, yaw=YAW + ang + 90 + R.uniform(-25, 25)), False)
            a.set_actor_location(a.get_actor_location() - unreal.Vector(0, 0, 0.25*100), False, False)
    else:
        P.box(x, y, 0.6 + h, 0.95 + h, 1.15, 1.15, D, yaw=ang); P.box(x, y, 0.95 + h, 1.05 + h, 1.25, 1.25, Wm, yaw=ang)   # capital
    return x, y, 0.6 + h
tops = {}
for ang in (22.5, -22.5, 67.5, 112.5, 157.5, -157.5, -112.5, -67.5):
    intact = ang in (22.5, -22.5, 67.5, 112.5)
    h = 4.2 if ang in (22.5, -22.5) else (3.6 if intact else R.uniform(1.0, 2.6))
    tops[ang] = pillar(ang, h, not intact)
for a1, a2 in ((22.5, -22.5), (67.5, 112.5)):            # lintels
    (x1, y1, z1), (x2, y2, z2) = tops[a1], tops[a2]; L = math.hypot(x2-x1, y2-y1) + 1.4; yaw = math.degrees(math.atan2(y2-y1, x2-x1))
    P.box((x1+x2)/2, (y1+y2)/2, z1 + 0.45 - 0.8, z1 + 0.45 + 0.05 - 0.8 + 0.85, L, 1.0, G, yaw=yaw)
    P.box((x1+x2)/2, (y1+y2)/2, z1 + 0.5 + 0.05, z1 + 0.5 + 0.17, L - 0.6, 1.05, Wm, yaw=yaw, col=False)
# altar: dais + natural rock at the vista edge
A = kit.Frame(CX, CY, FF + 0.8, YAW, "Env/Shrine/Altar", "Shrine_A")
A.box(3.4, 0, 0, 0.3, 2.6, 2.2, D); A.box(3.4, 0, 0.3, 0.55, 2.0, 1.7, G)
for sx in (-1, 1): A.box(3.4 + sx*1.32, 0, 0.02, 0.26, 0.05, 2.25, Wm, col=False)
rk = hv.spawn(wild.mesh_by("boulder_01_4k"), "Shrine_AltarRock", "Env/Shrine/Altar", *A.w(3.4, 0), FF + 0.8 + 0.5, yaw=YAW + 15, scale=(1.15, 1.0, 1.05))
o, e = rk.get_actor_bounds(False); top = (o.z + e.z)/100
# wall fragment with carved niche on the mountain side (-y)
Wf = kit.Frame(CX, CY, FF + 0.8, YAW, "Env/Shrine/Wall", "Shrine_W")
for x0, x1, h in ((-1.2, 0.2, 3.4), (0.2, 1.6, 4.1), (1.6, 3.0, 2.2)):
    kit.wall_x(Wf, x0, x1, -6.6, 0, h, 0.8, G, [((x0+x1)/2, 0.8, 0.9, 2.3)] if x0 == 0.2 else [])
Wf.box(0.9, -6.85, 0.9, 2.3, 0.8, 0.3, D, col=False)                                 # niche back
Wf.box(0.9, -6.25, 2.3, 2.5, 1.2, 0.2, Wm, col=False); Wf.box(0.9, -6.25, 0.78, 0.9, 1.1, 0.2, Wm, col=False)   # niche frame
for z in (1.0, 2.8): Wf.box(0.9, -6.18, z, z + 0.08, 4.2, 0.06, Wm, col=False)          # carved bands
for k in range(5): wild.rock(R, "Shrine_W_Rubble%d" % k, "Env/Shrine/Wall", *Wf.w(R.uniform(-1.5, 3.2), -5.4 + R.uniform(-0.4, 0.4)), R.uniform(0.25, 0.45), which=R.choice([4, 5]), z=FF + 0.8, col=False)
# broken stupa on the uphill side
St = kit.Frame(*kit.Frame(CX, CY, 0, YAW, "", "").w(-7.5, 4.5), FF, YAW, "Env/Shrine/Stupa", "Shrine_S")
St.box(0, 0, -1.5, 1.0, 4.4, 4.4, D); St.box(0, 0, 1.0, 1.15, 4.6, 4.6, Wm, col=False)
St.cyl(0, 0, 1.15, 2.3, 3.4, G); St.cyl(0, 0, 2.3, 2.4, 3.6, Wm, col=False)
St.box(0, 0, 1.4, 4.6, 3.3, 3.3, G, mesh=SPH)                                         # dome
St.box(0, 0, 4.2, 4.8, 0.9, 0.9, D); St.cyl(0, 0, 4.8, 5.6, 0.35, G)                  # harmika + broken spire
St.box(1.6, 1.4, 1.2, 2.2, 1.4, 0.9, G, pitch=25, roll=10, col=False)                 # fallen chunk of dome
# rubble + LOC
for k in range(14):
    a = R.uniform(0, 360); r = R.uniform(6.5, 9.5); x, y = r*math.cos(math.radians(a)), r*math.sin(math.radians(a))
    if 60 < a < 120: continue                                                         # keep the entrance clear
    wx, wy = F.w(x, y); wild.rock(R, "Shrine_Rubble%02d" % k, "Env/Shrine/Platform", wx, wy, R.uniform(0.2, 0.5), which=R.choice([4, 5]), col=False,
                                 z=FF + (0.8 if max(abs(x), abs(y)) < 6 else 0.4))
for a in EAS.get_all_level_actors():
    if a.get_actor_label() == "LOC_StaffAltar":
        wx, wy = A.w(3.4, 0); a.set_actor_location(unreal.Vector(wx*100, wy*100, top*100), False, False); print("LOC_StaffAltar z", round(top, 2))
print("saved", hv.save())

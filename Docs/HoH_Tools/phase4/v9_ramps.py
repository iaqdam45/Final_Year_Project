import sys, importlib, math, json, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import hv, kit
for m in (hv, kit): importlib.reload(m)
hv.clear("Ramp_")
H = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4/houses_out.json"))
TAN = math.tan(math.radians(28))
def ramp(label, folder, p0, p1):
    """walkable slab whose top runs from p0=(x,y,z) (low) to p1 (high)"""
    dx, dy, dz = p1[0]-p0[0], p1[1]-p0[1], p1[2]-p0[2]; L = math.sqrt(dx*dx + dy*dy + dz*dz)
    yaw = math.degrees(math.atan2(dy, dx)); pitch = math.degrees(math.atan2(dz, math.hypot(dx, dy)))
    m = ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2, (p0[2]+p1[2])/2 - 0.2)
    a = hv.spawn("/Engine/BasicShapes/Cube", label, folder, m[0], m[1], m[2], yaw=yaw, pitch=pitch, scale=(L/1 + 0.3, 2.2, 0.4))
    a.set_actor_scale3d(unreal.Vector(L + 0.3, 2.2, 0.4)); a.static_mesh_component.set_material(0, kit.M("StoneDark"))
for h in H:
    f = kit.Frame(h["x"], h["y"], h["floor"], h["yaw"], "", "")
    ds, hd = h["ds"], h["d"]/2; dx = None
    # recover door x from the stored door point
    r = math.radians(h["yaw"]); vx, vy = h["door"][0]-h["x"], h["door"][1]-h["y"]; dx = vx*math.cos(r) + vy*math.sin(r)
    top = h["floor"] + 0.2
    edge = f.w(dx, ds*(hd + 0.25))
    rise = top - hv.ground(*f.w(dx, ds*(hd + 1.0)))
    folder = "Env/Village/Houses/" + h["label"]
    if rise < 0.3: continue
    if rise <= 1.25:
        Lh = rise / TAN; e = f.w(dx, ds*(hd + 0.25 + Lh))
        ramp("Ramp_" + h["label"], folder, (e[0], e[1], hv.ground(*e) + 0.02), (edge[0], edge[1], top))
        print(h["label"], "front ramp", round(rise, 2))
    else:
        # landing at the door + ramp down along the facade toward the lower side
        lx0, ly0 = f.w(dx, ds*(hd + 0.25 + 0.8))
        f2 = kit.Frame(h["x"], h["y"], 0, h["yaw"], folder, "Ramp_" + h["label"] + "_L")
        f2.box(dx, ds*(hd + 0.25 + 0.8), hv.ground(lx0, ly0) - 0.6, top, 2.4, 1.6, "StoneDark")
        best = None
        for sx in (1, -1):
            Lh = (top - hv.ground(*f.w(dx + sx*(1.2 + 3), ds*(hd + 1.05)))) / TAN
            e = f.w(dx + sx*(1.2 + Lh), ds*(hd + 1.05)); ge = hv.ground(*e)
            Lh = (top - ge) / TAN; e = f.w(dx + sx*(1.2 + Lh), ds*(hd + 1.05)); ge = hv.ground(*e)
            if best is None or Lh < best[0]: best = (Lh, sx, e, ge)
        Lh, sx, e, ge = best; s0 = f.w(dx + sx*1.2, ds*(hd + 1.05))
        ramp("Ramp_" + h["label"], folder, (e[0], e[1], ge + 0.02), (s0[0], s0[1], top))
        print(h["label"], "landing+side ramp", round(rise, 2), "len", round(Lh, 1))
print("saved", hv.save())

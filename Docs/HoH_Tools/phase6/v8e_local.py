exec(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4/v8_walktest.py").read().split("P = vdata.PATHS")[0])
import kit
for lab in ("House_13", "House_SideStreet"):
    h = [x for x in H if x["label"] == lab][0]
    ra = [a for a in hv.EAS.get_all_level_actors() if a.get_actor_label() == "Ramp_" + lab][0]
    o = ra.get_actor_location(); fwd = ra.get_actor_forward_vector(); L = ra.get_actor_scale3d().x
    low = (o.x/100 - fwd.x*L/2*0.95 - fwd.x*1.0, o.y/100 - fwd.y*L/2*0.95 - fwd.y*1.0)
    f = kit.Frame(h["x"], h["y"], 0, h["yaw"], "", "")
    r = math.radians(h["yaw"]); vx, vy = h["door"][0]-h["x"], h["door"][1]-h["y"]; dx = vx*math.cos(r) + vy*math.sin(r)
    land = f.w(dx, h["ds"]*(h["d"]/2 + 1.05)); door = f.w(dx, h["ds"]*(h["d"]/2 - 0.3)); ins = f.w(dx + 1.5, 0)
    walk(lab + " via ramp", [low, (o.x/100 + fwd.x*L/2*0.8, o.y/100 + fwd.y*L/2*0.8), land, door, ins], step=0.4)
walk("fort approach (to wall)", [(-130, 30), (-150, -40), (-163, -78)])

import sys, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4")
import hv
EAS = hv.EAS
hv.clear("Cliff_LedgeFillStart")
slab = unreal.load_asset("/Game/HunzaValley/Meshes/Rocks/SM_HV_yh4kdib"); sb = slab.get_bounding_box()
def slab_between(label, p0, z0, p1, z1, width=2.4, thick=0.5):
    Ln = math.dist(p0, p1); yaw = math.degrees(math.atan2(p1[1]-p0[1], p1[0]-p0[0]))
    sc = (Ln*100/(sb.max.x - sb.min.x), width*100/(sb.max.y - sb.min.y), thick*100/(sb.max.z - sb.min.z))
    pitch = math.degrees(math.atan2(z1 - z0, Ln)); mx, my = (p0[0]+p1[0])/2, (p0[1]+p1[1])/2
    bx, by = (sb.min.x + sb.max.x)/200*sc[0], (sb.min.y + sb.max.y)/200*sc[1]; dx, dy = hv.rot(bx, by, yaw)
    return hv.spawn("/Game/HunzaValley/Meshes/Rocks/SM_HV_yh4kdib", label, "Env/CliffPath", mx - dx, my - dy, (z0 + z1)/2 - thick - sb.min.z/100*sc[2],
                    yaw=yaw, pitch=pitch, scale=sc, mats=["/Game/HunzaEnv/Materials/MI_Hunza_Rock_yh4kdib"])
# path line (330,138)->(400,118); start on solid ledge at x=388.6, end tucked 0.4 m under slab 1's start (x=391.6)
def P(x): t = (x - 330)/70; return (330 + 70*t, 138 - 20*t)
slab_between("Cliff_LedgeFillStart", P(388.4), hv.ground(*P(388.4)) + 0.02, P(391.8), 89.04)
# forest choke side blockers: 26 m -> 12 m
n = 0
for a in EAS.get_all_level_actors():
    if a.get_actor_label().startswith("FBlock_Choke") and "_Side" in a.get_actor_label():
        s = a.get_actor_scale3d(); a.set_actor_scale3d(unreal.Vector(12.0, s.y, s.z)); n += 1
print("side blockers shortened", n, "saved", hv.save())

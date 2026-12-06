import sys, math, unreal, random; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; R = random.Random(9)
hv.clear("BD_HV_EastRidge")
# (x, y, ground z guess, scale, yaw, mesh, mi)
RK = "/Game/HunzaValley/Meshes/Rocks/SM_HV_"; HE = "/Game/HunzaEnv/Materials/MI_Hunza_Rock_"
P = [(1500, -260, 60, 120, 75, "yickafjr"), (1700, 330, 60, 140, -80, "yh4ncfz"), (2200, -420, 80, 170, 60, "yickafjr"), (2500, 520, 90, 190, -70, "yidvbd0"),
     (3100, -150, 120, 200, 20, "yh4ncfz"), (1350, 210, 40, 90, -60, "yidvbd0")]
for i, (x, y, z, s, yaw, n) in enumerate(P):
    a = hv.spawn(RK + n, "BD_HV_EastRidge_%d" % i, "Env/Backdrop", x, y, z - 0.25*s, yaw=yaw, scale=(s, s*0.8, s*R.uniform(0.7, 0.95)), mats=[HE + n], collide=False)
    a.static_mesh_component.set_editor_property("can_ever_affect_navigation", False)
print("saved", hv.save())

import sys, json, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/p4"); import importlib, hv; importlib.reload(hv)
W = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/859822448952/scratchpad/esc/wA.json"))
print("cleared", hv.clear("EscBlock_"))
CC = unreal.CollisionChannel; CR = unreal.CollisionResponseType
with unreal.ScopedEditorTransaction("Escape blockers"):
    for i, (x1, y1, x2, y2, z0, z1) in enumerate(W):
        L = math.hypot(x2-x1, y2-y1); yaw = math.degrees(math.atan2(y2-y1, x2-x1))
        a = hv.spawn("/Engine/BasicShapes/Cube", "EscBlock_%03d" % i, "Env/Blockers/Escape", (x1+x2)/2, (y1+y2)/2, (z0+z1)/2, yaw=yaw,
                     scale=(L+1.2, 1.0, z1-z0))
        a.set_actor_hidden_in_game(True); c = a.static_mesh_component
        c.set_collision_profile_name("BlockAll")
        c.set_collision_response_to_channel(CC.ECC_CAMERA, CR.ECR_IGNORE)
        c.set_collision_response_to_channel(CC.ECC_VISIBILITY, CR.ECR_IGNORE)
        c.set_cast_shadow(False); c.set_visibility(False)
        c.set_editor_property("can_ever_affect_navigation", False)
print("placed", len(W))
print("saved", hv.save())

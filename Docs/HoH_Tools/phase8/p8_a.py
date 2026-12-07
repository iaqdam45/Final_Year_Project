import sys, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; V = unreal.Vector
for p in ("EdgeBlock_", "NAV_"): hv.clear(p)
ws = hv.world.get_world_settings(); ws.set_editor_property("kill_z", -6000.0); print("killz", ws.get_editor_property("kill_z"))
E = 1000.0
for k, (x, y, sx, sy) in enumerate([(E, 0, 4, 2020), (-E, 0, 4, 2020), (0, E, 2020, 4), (0, -E, 2020, 4)]):
    a = hv.spawn("/Engine/BasicShapes/Cube", "EdgeBlock_%d" % k, "Env/Blockers", x, y, 450, scale=(sx, sy, 1200))
    a.set_actor_scale3d(V(sx, sy, 1200)); a.set_actor_hidden_in_game(True); c = a.static_mesh_component
    c.set_collision_profile_name("BlockAll"); c.set_editor_property("can_ever_affect_navigation", False); c.set_cast_shadow(False)
# nav volumes: (name, centre x,y,z, half extents m)
NV = [("Village", -60, 230, 70, 330, 400, 90), ("Forest", 20, -240, 130, 180, 270, 90), ("DarkValleyPath", 650, -200, 130, 130, 280, 80),
      ("AmbushClearing", 672, -275, 100, 60, 60, 40), ("GatePlaza", 750, -425, 110, 70, 50, 40), ("BossArena", 783, -528, 105, 50, 50, 40)]
for n, x, y, z, hx, hy, hz in NV:
    a = EAS.spawn_actor_from_class(unreal.NavMeshBoundsVolume, V(x*100, y*100, z*100)); a.set_actor_label("NAV_" + n); a.set_folder_path("Env/Navigation")
    o, e = a.get_actor_bounds(False); bx = max(e.x, 1.0)
    a.set_actor_scale3d(V(hx*100/bx, hy*100/bx, hz*100/bx)); o, e = a.get_actor_bounds(False); print(n, "extent m", round(e.x/100), round(e.y/100), round(e.z/100), "base", bx)
try: unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); unreal.SystemLibrary.execute_console_command(hv.world, "RebuildNavigation")
except Exception as e: print(e)
print("saved", hv.save())
# main menu: Open Level -> L_HunzaValley
B = unreal.BlueprintEditorLibrary; w = unreal.load_asset("/Game/Widgets/WBP_MainMenu")
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
g = B.find_event_graph(w)
n = [x for x in BT.find_nodes(g) if B.get_node_title(x).startswith("Open Level")][0]
print("before", [ (p, BT.get_pin_value(n, p)) for p in ("LevelName",) ] if hasattr(BT, "get_pin_value") else "")
BT.set_pin_value(n, "LevelName", "L_HunzaValley")
print("compile", B.compile_blueprint(w), unreal.EditorAssetLibrary.save_asset("/Game/Widgets/WBP_MainMenu", only_if_is_dirty=False))

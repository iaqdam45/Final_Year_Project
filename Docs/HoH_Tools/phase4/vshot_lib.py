import unreal, builtins, os, glob
UES = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
UES.set_level_viewport_camera_info(unreal.Vector(X*100, Y*100, Z*100), unreal.Rotator(roll=0, pitch=PITCH, yaw=YAW))
LES = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); LES.editor_set_game_view(True); LES.editor_set_viewport_realtime(True); LES.editor_invalidate_viewports()
D = unreal.Paths.project_saved_dir() + "Screenshots/WindowsEditor/"
for f in glob.glob(D + "*.png"): 
    try: os.remove(f)
    except Exception: pass
if getattr(builtins, "_cl_vs", None): unreal.unregister_slate_post_tick_callback(builtins._cl_vs)
builtins._cl_vs_t = 0.0
def _t(dt):
    builtins._cl_vs_t += dt
    if builtins._cl_vs_t > 4.0:
        unreal.unregister_slate_post_tick_callback(builtins._cl_vs); builtins._cl_vs = None
        unreal.AutomationLibrary.take_high_res_screenshot(960, 540, D + "shot.png")
builtins._cl_vs = unreal.register_slate_post_tick_callback(_t)
print(D)

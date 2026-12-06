# Scene-capture preview from an arbitrary viewpoint (metres). Exec'd with LABEL, X, Y, Z, PITCH, YAW, FOV, W, H, FRAMES set.
import unreal, builtins, os
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
OUTDIR = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh/shots"
cap = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "ZZ_ClaudePreviewCapture"]
cap = cap[0] if cap else EAS.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0))
cap.set_actor_label("ZZ_ClaudePreviewCapture")
cap.set_actor_location_and_rotation(unreal.Vector(X * 100, Y * 100, Z * 100), unreal.Rotator(roll=0, pitch=PITCH, yaw=YAW), False, False)
sc = cap.capture_component2d
rt = getattr(builtins, "_claude_hrt", None)
if rt is None or rt.size_x != W:
    rt = unreal.RenderingLibrary.create_render_target2d(world, W, H, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
    builtins._claude_hrt = rt
sc.set_editor_property("texture_target", rt)
sc.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
sc.set_editor_property("fov_angle", FOV)
sc.set_editor_property("capture_every_frame", False)
sc.set_editor_property("capture_on_movement", False)
sc.set_editor_property("always_persist_rendering_state", True)
if getattr(builtins, "_claude_hshot_h", None):
    unreal.unregister_slate_post_tick_callback(builtins._claude_hshot_h); builtins._claude_hshot_h = None
builtins._claude_hshot_n = 0
fn = LABEL + ".png"
try: os.remove(os.path.join(OUTDIR, fn))
except Exception: pass
def _t(dt):
    builtins._claude_hshot_n += 1
    sc.capture_scene()
    if builtins._claude_hshot_n >= FRAMES:
        unreal.unregister_slate_post_tick_callback(builtins._claude_hshot_h); builtins._claude_hshot_h = None
        unreal.RenderingLibrary.export_render_target(world, rt, OUTDIR, fn)
builtins._claude_hshot_h = unreal.register_slate_post_tick_callback(_t)
print("capturing", LABEL)

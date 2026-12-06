import unreal
UES = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); LES = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
UES.set_level_viewport_camera_info(unreal.Vector(X*100, Y*100, Z*100), unreal.Rotator(roll=0, pitch=PITCH, yaw=YAW))
LES.editor_set_game_view(True); LES.editor_set_viewport_realtime(True); LES.editor_invalidate_viewports()

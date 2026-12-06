import unreal
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
cm = pl.get_editor_property("character_movement")
for k in ["air_control", "air_control_boost_multiplier", "gravity_scale", "jump_z_velocity", "max_acceleration", "max_walk_speed", "max_step_height", "perch_radius_threshold", "ledge_check_threshold", "can_walk_off_ledges"]:
    try: print(k, cm.get_editor_property(k))
    except Exception as e: print(k, "ERR", e)
print("jump max hold", pl.get_editor_property("jump_max_hold_time"))

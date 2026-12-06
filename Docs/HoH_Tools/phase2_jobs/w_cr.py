import unreal, builtins, time
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
pc = pl.get_controller(); cm = pl.get_editor_property("character_movement")
sub = [o for o in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if not o.get_name().startswith("Default__")][0]
MV = unreal.load_object(None, "/Game/Input/Actions/IA_Move.IA_Move")
B = builtins; B._cl = []; B._ct0 = time.time()
pl.set_actor_location(unreal.Vector(80300, -42800, 10490), False, True)
def tick(dt):
    t = time.time() - B._ct0; L = pl.get_actor_location()
    if t < 0.3: return
    if not cm.is_crouching(): pl.crouch(False)
    pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=-90.0))
    sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
    B._cl.append((round(t, 1), round(L.y / 100, 2), round(L.z / 100, 2), cm.is_crouching(), round(pl.capsule_component.get_scaled_capsule_half_height())))
    if t > 6: unreal.unregister_slate_post_tick_callback(B._ch)
B._ch = unreal.register_slate_post_tick_callback(tick)
print("started")

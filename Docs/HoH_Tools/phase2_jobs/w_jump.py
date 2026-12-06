import unreal, builtins, time, math
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
W = pl.get_world(); pc = pl.get_controller()
sub = [o for o in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if not o.get_name().startswith("Default__")][0]
MV = unreal.load_object(None, "/Game/Input/Actions/IA_Move.IA_Move"); JP = unreal.load_object(None, "/Game/Input/Actions/IA_Jump.IA_Jump")
pl.set_actor_location(unreal.Vector(70200, -44700, 10500), False, True)
builtins._jl = []; builtins._jt0 = time.time()
def tick(dt):
    t = time.time() - builtins._jt0
    if t > 0.5:
        pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=0.0))
        sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
        if int(t * 10) % 7 == 0: sub.inject_input_vector_for_action(JP, unreal.Vector(1, 0, 0), [], [])
    L = pl.get_actor_location(); builtins._jl.append((round(t, 1), round(L.x / 100, 1), round(L.z / 100 - 0.77, 2)))
    if t > 14: unreal.unregister_slate_post_tick_callback(builtins._jh)
builtins._jh = unreal.register_slate_post_tick_callback(tick)
print("started")

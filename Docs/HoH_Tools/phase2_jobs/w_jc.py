import unreal, builtins, time, math
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
W = pl.get_world(); pc = pl.get_controller()
sub = [o for o in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if not o.get_name().startswith("Default__")][0]
MV = unreal.load_object(None, "/Game/Input/Actions/IA_Move.IA_Move"); JP = unreal.load_object(None, "/Game/Input/Actions/IA_Jump.IA_Jump"); CR = unreal.load_object(None, "/Game/Input/Actions/IA_Crouch.IA_Crouch")
B = builtins; B._jl = []; B._jt0 = time.time(); B._ph = 0
def tp(x, y, z): pl.set_actor_location(unreal.Vector(x * 100, y * 100, z * 100), False, True)
def tick(dt):
    t = time.time() - B._jt0; L = pl.get_actor_location()
    if B._ph == 0: tp(702.0, -447.0, 105.0); B._ph = 1
    elif B._ph == 1 and t < 16:     # staircase, forward + repeated jump
        if t > 0.5:
            pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=0.0))
            sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
            if int(t * 10) % 7 == 0: sub.inject_input_vector_for_action(JP, unreal.Vector(1, 0, 0), [], [])
        B._jl.append(("J", round(t, 1), round(L.x / 100, 1), round(L.y / 100, 1), round(L.z / 100, 2)))
    elif B._ph == 1: tp(803.0, -425.0, 105.0); B._ph = 2
    elif B._ph == 2 and t < 21:    # overhang, standing walk
        pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=-90.0))
        sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
        B._jl.append(("S", round(t, 1), round(L.x / 100, 1), round(L.y / 100, 1), round(L.z / 100, 2)))
    elif B._ph == 2: B._ph = 3
    elif B._ph == 3 and t < 30:    # crouch + walk
        pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=-90.0))
        if t < 21.3: sub.inject_input_vector_for_action(CR, unreal.Vector(1, 0, 0), [], [])
        sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
        B._jl.append(("C", round(t, 1), round(L.x / 100, 1), round(L.y / 100, 1), round(L.z / 100, 2), pl.get_editor_property("character_movement").is_crouching()))
    elif B._ph == 3: B._ph = 4; unreal.unregister_slate_post_tick_callback(B._jh)
B._jh = unreal.register_slate_post_tick_callback(tick)
print("started")

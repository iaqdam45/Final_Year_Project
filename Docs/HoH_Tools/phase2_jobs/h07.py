import unreal
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
sun = [a for a in EAS.get_all_level_actors() if a.get_actor_label() == "DirectionalLight"][0]
sun.set_actor_rotation(unreal.Rotator(roll=0, pitch=-32, yaw=-150), False)
print(sun.get_actor_rotation())

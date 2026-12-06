import unreal
P = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None]
for p in P: print(p.get_name(), p.get_actor_location(), p.get_world().get_name())

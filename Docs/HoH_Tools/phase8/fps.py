import unreal, builtins, time, json
U = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem); W = unreal.EditorLevelLibrary.get_editor_world()
L = {a.get_actor_label(): a.get_actor_location() for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label().startswith("LOC_")}
SP = [("Village", "LOC_VillageCenter", 90), ("Forest", "LOC_ForestLog_1", 0), ("Trail", "LOC_Shelter_2", 300), ("DarkValley", "LOC_AmbushClearing", 270), ("Arena", "LOC_BossArena", 90)]
st = {"i": -1, "t0": 0, "dts": [], "res": {}}
for c in ("r.ScreenPercentage 66.7", "t.MaxFPS 0", "r.VSyncEditor 0"): unreal.SystemLibrary.execute_console_command(W, c)
def tick(dt):
    now = time.time()
    if st["i"] == -1 or now - st["t0"] > 9:
        if st["i"] >= 0: d = sorted(st["dts"]); st["res"][SP[st["i"]][0]] = {"avg_fps": round(len(d)/sum(d), 1), "p95_ms": round(d[int(len(d)*0.95)]*1000, 1), "n": len(d)}
        st["i"] += 1; st["dts"] = []; st["t0"] = now
        if st["i"] >= len(SP):
            unreal.unregister_slate_post_tick_callback(builtins._fps_h); open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p8/fps.json", "w").write(json.dumps(st["res"])); return
        n, loc, yaw = SP[st["i"]]; p = L[loc]
        U.set_level_viewport_camera_info(unreal.Vector(p.x, p.y, p.z + 170), unreal.Rotator(roll=0, pitch=-5, yaw=yaw))
    elif now - st["t0"] > 4: st["dts"].append(dt)
builtins._fps_h = unreal.register_slate_post_tick_callback(tick); print("started")

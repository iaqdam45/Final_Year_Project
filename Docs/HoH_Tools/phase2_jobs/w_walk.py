import unreal, builtins, time, json, math
LOG = r"C:/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh/walk_log.txt"
LEGS = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh/legs.json"))
pl = [o for o in unreal.ObjectIterator(unreal.Character) if not o.get_name().startswith("Default__") and o.get_world() is not None][0]
W = pl.get_world(); pc = pl.get_controller()
sub = [o for o in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if not o.get_name().startswith("Default__")][0]
MV = unreal.load_object(None, "/Game/Input/Actions/IA_Move.IA_Move"); JP = unreal.load_object(None, "/Game/Input/Actions/IA_Jump.IA_Jump")
for a in unreal.GameplayStatics.get_all_actors_of_class(W, unreal.StaticMeshActor):
    if a.get_actor_label() == "Gate_DarkValley": a.set_actor_enable_collision(False); print("gate collision off for test")
unreal.SystemLibrary.execute_console_command(W, "slomo 3")
def gnd(x, y):
    hit = unreal.SystemLibrary.line_trace_single(W, unreal.Vector(x * 100, y * 100, 200000), unreal.Vector(x * 100, y * 100, -20000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [pl], unreal.DrawDebugTrace.NONE, True)
    return hit.to_tuple()[4].z / 100.0 if hit else 0.0
def tp(x, y):
    pl.set_actor_location(unreal.Vector(x * 100, y * 100, (gnd(x, y) + 1.1) * 100), False, True)
S = builtins._hv = dict(li=0, wi=1, t0=None, chk=None, stuck=0, jump=0, dist=0.0, last=None, lines=[], falls=0, done=False)
def now(): return unreal.GameplayStatics.get_time_seconds(W)
def log(s):
    S["lines"].append(s)
    with open(LOG, "w") as f: f.write("\n".join(S["lines"]) + "\n")
log("walk test start, gate collision disabled for the test, slomo 3")
def start_leg():
    L = LEGS[S["li"]]; p0 = L["pts"][0]; loc = pl.get_actor_location()
    if math.hypot(loc.x / 100 - p0[0], loc.y / 100 - p0[1]) > 4: tp(*p0)
    S.update(wi=1, t0=now(), chk=(now(), None), stuck=0, dist=0.0, last=None, stucks=[], zmin=1e9, zmax=-1e9)
start_leg()
def tick(dt):
    if S["done"]: return
    try:
        L = LEGS[S["li"]]; pts = L["pts"]; t = now(); loc = pl.get_actor_location(); x, y, z = loc.x / 100, loc.y / 100, loc.z / 100
        if S["last"] is not None: S["dist"] += math.hypot(x - S["last"][0], y - S["last"][1])
        S["last"] = (x, y); S["zmin"] = min(S["zmin"], z); S["zmax"] = max(S["zmax"], z)
        if pl.get_velocity().z < -1200: S["falls"] += 1
        tx, ty = pts[S["wi"]]; d = math.hypot(tx - x, ty - y)
        if d < (1.6 if S["wi"] == len(pts) - 1 else 2.5):
            S["wi"] += 1; S["chk"] = (t, None)
            if S["wi"] >= len(pts):
                el = t - S["t0"]
                log("%-26s %6.1f s  walked %6.1f m  target %s  z %.0f..%.0f  stuck %s" % (L["name"], el, S["dist"], L["target"], S["zmin"], S["zmax"], S["stucks"] or "none"))
                S["li"] += 1
                if S["li"] >= len(LEGS):
                    S["done"] = True; log("ALL LEGS DONE; fast-falls %d" % S["falls"]); unreal.SystemLibrary.execute_console_command(W, "slomo 1")
                    unreal.unregister_slate_post_tick_callback(builtins._hv_h); return
                start_leg()
            return
        yaw = math.degrees(math.atan2(ty - y, tx - x))
        pc.set_control_rotation(unreal.Rotator(roll=0.0, pitch=0.0, yaw=yaw))
        sub.inject_input_vector_for_action(MV, unreal.Vector(0, 1, 0), [], [])
        if S["jump"] > 0: sub.inject_input_vector_for_action(JP, unreal.Vector(1, 0, 0), [], []); S["jump"] -= 1
        ct, cd = S["chk"]
        if cd is None: S["chk"] = (t, d)
        elif t - ct > 1.5:
            if cd - d < 0.6:
                S["stuck"] += 1
                if S["stuck"] == 1: S["jump"] = 6
                if S["stuck"] >= 3:
                    S["stucks"].append((round(x), round(y), round(z)))
                    tp(tx, ty); S["stuck"] = 0
            else: S["stuck"] = 0
            S["chk"] = (t, d)
    except Exception as e:
        S["done"] = True; log("ERROR " + repr(e)); unreal.unregister_slate_post_tick_callback(builtins._hv_h)
builtins._hv_h = unreal.register_slate_post_tick_callback(tick)
print("walker started")

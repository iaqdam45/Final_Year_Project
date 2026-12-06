import sys, math, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; world = unreal.EditorLevelLibrary.get_editor_world(); V = unreal.Vector
fort = [a for a in EAS.get_all_level_actors() if str(a.get_folder_path()) == "Env/Village/Fort"]
bx = [a.get_actor_bounds(False) for a in fort]; fz = max((o.z + e.z) for o, e in bx)/100; fx = sum(o.x for o, e in bx)/len(bx)/100; fy = sum(o.y for o, e in bx)/len(bx)/100
print("fort top", round(fx), round(fy), round(fz))
L = {a.get_actor_label(): a.get_actor_location() for a in EAS.get_all_level_actors() if a.get_actor_label().startswith("LOC_")}
TG = {"fort": [(fx, fy, fz - d) for d in (0, 4, 8, 12)], "needle": [(-1900, -5300, h) for h in (1700, 1850, 1920)], "peak": [(700, 8600, h) for h in (3500, 5000, 6000)],
      "gorge": [(592, -58, 130), (600, -80, 135), (585, -40, 128)]}
BLK = set()
SP = ["LOC_VillageCenter", "LOC_VillageEntrance", "LOC_KarimHouse", "LOC_VillageEastGate", "LOC_ForestEdge", "LOC_TrailStart", "LOC_Shelter_2", "LOC_BabaHut", "LOC_CliffPathStart", "LOC_StaffAltar", "LOC_FirstApple", "LOC_StartCube"]
def vis(p, t):
    r = unreal.SystemLibrary.line_trace_single(world, V(p.x, p.y, p.z + 170), V(t[0]*100, t[1]*100, t[2]*100), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    if r is None: return True, None
    a = r.to_tuple()[9]; l = a.get_actor_label() if a else "?"
    if l.startswith(("Fort_", "BD_")): return True, l
    if l.startswith("Poplar_P6_"): BLK.add(l)
    return False, l
for s in SP:
    p = L[s]; row = []
    for k, ts in TG.items():
        res = [vis(p, t) for t in ts]; ok = sum(1 for v, _ in res if v)
        row.append("%s %d/%d%s" % (k, ok, len(ts), "" if ok else " (" + str(res[0][1])[:22] + ")"))
    print(s.ljust(22), " | ".join(row))

print('P6 poplar blockers', sorted(BLK))

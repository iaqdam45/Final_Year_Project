import unreal, sys; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/026539133711/scratchpad/p4")
import importlib, hv; importlib.reload(hv)
for a in hv.EAS.get_all_level_actors():
    if a.get_actor_label().startswith("ZZT_") and a.get_actor_label()!="ZZT_floor": hv.EAS.destroy_actor(a)
lst = [p.split(".")[0] for p in hv.EAL.list_assets("/Game/assets/TexturedFort", False, False) if "fortFinal" in p]
for p in lst:
    if not isinstance(unreal.load_asset(p), unreal.StaticMesh): continue
    a = hv.spawn(p, "ZZT_f", "ZZTemp", -20, 0, 1500, scale=(100,100,100))
b = a.get_actor_bounds(False); print("one piece bounds m", b[1].x/50, b[1].y/50, b[1].z/50)
import unreal
AR = unreal.AssetRegistryHelpers.get_asset_registry()
f = unreal.ARFilter(class_paths=[unreal.TopLevelAssetPath("/Script/Engine","MaterialInstanceConstant")], recursive_paths=True, package_paths=["/Game/HunzaEnv"])
print([str(x.package_name).split("/")[-1] for x in AR.get_assets(f) if "Aspen" in str(x.package_name) or "Snow" in str(x.package_name) or "barren" in str(x.package_name).lower()])
hv.spawn("/Game/DZ_Assets/DZ_Trees/Meshes/Aspen/SM_Columnar_Aspen_1","ZZT_t1","ZZTemp",15,-5,1500)
hv.spawn("/Game/assets/trees/tree2/barrenTree","ZZT_t2","ZZTemp",25,-5,1500, scale=(0.09,0.09,0.09))

import unreal, toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
B = unreal.BlueprintEditorLibrary; EAL = unreal.EditorAssetLibrary
P = "/Game/HunzaValley/Blueprints/BP_LightingManager"
if not EAL.does_asset_exist(P):
    f = unreal.BlueprintFactory(); f.set_editor_property("parent_class", unreal.Actor)
    unreal.AssetToolsHelpers.get_asset_tools().create_asset("BP_LightingManager", "/Game/HunzaValley/Blueprints", unreal.Blueprint, f)
bp = unreal.load_asset(P)
fl = B.get_basic_type_by_name("real"); it = B.get_basic_type_by_name("int")
lc = B.get_struct_type(unreal.LinearColor.static_struct())
def obj(c): return B.get_object_reference_type(c)
V = [("Preset", it), ("Sun", obj(unreal.DirectionalLight)), ("Fog", obj(unreal.ExponentialHeightFog)), ("Sky", obj(unreal.SkyLight)),
     ("SunPitch", B.get_array_type(fl)), ("SunIntensity", B.get_array_type(fl)), ("SunColor", B.get_array_type(lc)),
     ("SkyIntensity", B.get_array_type(fl)), ("FogDensity", B.get_array_type(fl)), ("FogColor", B.get_array_type(lc)), ("VolFogExtinction", B.get_array_type(fl))]
for n, t in V:
    try: print(n, B.add_member_variable(bp, n, t))
    except Exception as e: print(n, "ERR", e)
    B.set_blueprint_variable_instance_editable(bp, n, True)
B.compile_blueprint(bp)
g = B.find_event_graph(bp)
for q in ("SetIntensity", "SetLightColor", "SetFogDensity", "SetFogInscatteringColor", "SetVolumetricFogExtinctionScale", "SetActorRotation", "Get(a copy)", "GetLightComponent", "GetComponent"):
    print(q, [str(x) for x in BT.find_node_types(g, q)][:5])

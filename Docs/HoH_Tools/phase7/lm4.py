import unreal, toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
B = unreal.BlueprintEditorLibrary; EAL = unreal.EditorAssetLibrary
bp = unreal.load_asset("/Game/HunzaValley/Blueprints/BP_LightingManager"); g = B.find_event_graph(bp)
for n in BT.find_nodes(g): BT.delete_node(n)
print([str(x) for x in BT.find_node_types(g, "ExponentialHeightFog|GetComponent")][:4])
code = '''
(event Custom|ApplyPreset
  (bind i (Variables|Default|GetPreset))
  (bind sc (Class|Light|GetLightComponent :self (Variables|Default|GetSun)))
  (Rendering|Components|Light|SetIntensity :self sc :NewIntensity (Utilities|Array|Get(acopy) (Variables|Default|GetSunIntensity) i))
  (Rendering|Components|Light|SetLightColor :self sc :NewLightColor (Utilities|Array|Get(acopy) (Variables|Default|GetSunColor) i))
  (Transformation|SetActorRotation :self (Variables|Default|GetSun) :NewRotation (Math|Rotator|MakeRotator 0 (Utilities|Array|Get(acopy) (Variables|Default|GetSunPitch) i) -150))
  (bind kc (Class|SkyLight|GetLightComponent :self (Variables|Default|GetSky)))
  (Rendering|Components|SkyLight|SetIntensity :self kc :NewIntensity (Utilities|Array|Get(acopy) (Variables|Default|GetSkyIntensity) i))
  (bind fc (Class|ExponentialHeightFog|GetComponent :self (Variables|Default|GetFog)))
  (Rendering|Components|ExponentialHeightFog|SetFogDensity :self fc :Value (Utilities|Array|Get(acopy) (Variables|Default|GetFogDensity) i))
  (Rendering|Components|ExponentialHeightFog|SetFogInscatteringColor :self fc :Value (Utilities|Array|Get(acopy) (Variables|Default|GetFogColor) i))
  (Rendering|VolumetricFog|SetVolumetricFogExtinctionScale :self fc :NewValue (Utilities|Array|Get(acopy) (Variables|Default|GetVolFogExtinction) i)))
'''
with toolset_registry.tool_raising_exceptions():
    BT.write_graph_dsl(g, code)
print("compile", B.compile_blueprint(bp))
for gg in [g] + [x for x in [B.find_graph(bp, "ApplyPreset")] if x]:
    ed = unreal.BlueprintGraphEditor.get_graph_editor(gg)
    print(gg.get_name(), "errors", [B.get_node_title(n) for n in ed.list_nodes_with_errors()], "warn", [B.get_node_title(n) for n in ed.list_nodes_with_warnings()])
B.compile_blueprint(bp)
t = [str(x) for x in BT.find_node_types(g, "ApplyPreset")]; print(t)
call = [x for x in t if "AddEvent" not in x and "Custom" not in x][0]
with toolset_registry.tool_raising_exceptions(): BT.write_graph_dsl(g, "(event EventBeginPlay (%s))" % call)
print("compile2", B.compile_blueprint(bp))
EAL.save_asset(bp.get_path_name(), only_if_is_dirty=False)

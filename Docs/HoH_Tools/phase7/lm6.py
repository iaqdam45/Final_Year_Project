import unreal, toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
B = unreal.BlueprintEditorLibrary; EAL = unreal.EditorAssetLibrary
bp = unreal.load_asset("/Game/HunzaValley/Blueprints/BP_LightingManager"); g = B.find_event_graph(bp)
for n in BT.find_nodes(g): BT.delete_node(n)
B.add_member_variable(bp, "SunYaw", B.get_array_type(B.get_basic_type_by_name("real"))); B.set_blueprint_variable_instance_editable(bp, "SunYaw", True)
B.add_member_variable(bp, "FogComp", B.get_object_reference_type(unreal.ExponentialHeightFogComponent)); B.set_blueprint_variable_instance_editable(bp, "FogComp", True)
B.add_member_variable(bp, "SkyComp", B.get_object_reference_type(unreal.SkyLightComponent)); B.set_blueprint_variable_instance_editable(bp, "SkyComp", True)
B.compile_blueprint(bp)
body = '''
  (bind i (Variables|Default|GetPreset))
  (bind sc (Class|Light|GetLightComponent (Variables|Default|GetSun)))
  (Rendering|Components|Light|SetIntensity :self sc :NewIntensity (Utilities|Array|Get(acopy) (Variables|Default|GetSunIntensity) i))
  (Rendering|Components|Light|SetLightColor :self sc :NewLightColor (Utilities|Array|Get(acopy) (Variables|Default|GetSunColor) i))
  (Transformation|SetActorRotation :self (Variables|Default|GetSun) :NewRotation (Math|Rotator|MakeRotator 0 (Utilities|Array|Get(acopy) (Variables|Default|GetSunPitch) i) (Utilities|Array|Get(acopy) (Variables|Default|GetSunYaw) i)))
  (Rendering|Components|SkyLight|SetIntensity :self (Variables|Default|GetSkyComp) :NewIntensity (Utilities|Array|Get(acopy) (Variables|Default|GetSkyIntensity) i))
  (Rendering|Components|ExponentialHeightFog|SetFogDensity :self (Variables|Default|GetFogComp) :Value (Utilities|Array|Get(acopy) (Variables|Default|GetFogDensity) i))
  (Rendering|Components|ExponentialHeightFog|SetFogInscatteringColor :self (Variables|Default|GetFogComp) :Value (Utilities|Array|Get(acopy) (Variables|Default|GetFogColor) i))
  (Rendering|VolumetricFog|SetVolumetricFogExtinctionScale :self (Variables|Default|GetFogComp) :NewValue (Utilities|Array|Get(acopy) (Variables|Default|GetVolFogExtinction) i)))
'''
with toolset_registry.tool_raising_exceptions():
    BT.write_graph_dsl(g, "(event Custom|ApplyPreset" + body + "\n(event EventBeginPlay" + body)
print("compile", B.compile_blueprint(bp))
ed = unreal.BlueprintGraphEditor.get_graph_editor(g)
print("errors", [B.get_node_title(n) for n in ed.list_nodes_with_errors()], "warn", [B.get_node_title(n) for n in ed.list_nodes_with_warnings()])
# preset data: 0 Morning Mist, 1 Dusk Fog, 2 Night Fog, 3 Post-Attack Fog
C = lambda r, g_, b: unreal.LinearColor(r, g_, b, 1)
cdo = unreal.get_default_object(bp.generated_class())
for k, v in {"SunPitch": [-16.0, -5.0, -35.0, -24.0], "SunYaw": [-150.0, 20.0, -110.0, -150.0], "SunIntensity": [80000.0, 22000.0, 1500.0, 45000.0],
             "SunColor": [C(1, .9, .78), C(1, .55, .3), C(.45, .55, 1), C(.95, .7, .6)], "SkyIntensity": [1.0, .8, .35, .7],
             "FogDensity": [.035, .03, .045, .065], "FogColor": [C(0, 0, 0), C(0, 0, 0), C(0, 0, 0), C(0, 0, 0)],
             "VolFogExtinction": [1.6, 1.4, 2.0, 3.0]}.items(): cdo.set_editor_property(k, v)
print(EAL.save_asset(bp.get_path_name(), only_if_is_dirty=False))

import sys, unreal; sys.path.insert(0, r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4"); import hv
EAS = hv.EAS; V = unreal.Vector; W = hv.world; EAL = unreal.EditorAssetLibrary
A = {a.get_actor_label(): a for a in EAS.get_all_level_actors()}
for p in ("LM_", "LFV_River", "LFV_Trail", "LFV_Dark", "PPV_DarkValley", "PL_DarkGlow", "AMB_", "FX_Snow", "FX_Spindrift"): hv.clear(p)
def sp(cls, label, folder, x, y, z, rot=None):
    a = EAS.spawn_actor_from_class(cls, V(x*100, y*100, z*100), rot or unreal.Rotator(0, 0, 0)); a.set_actor_label(label); a.set_folder_path(folder); return a
# --- 1. global light/fog retune (Morning Mist default) ---
sun = A["DirectionalLight"]; d = sun.light_component
d.set_editor_property("volumetric_scattering_intensity", 2.0); d.set_editor_property("enable_light_shaft_bloom", True); d.set_editor_property("bloom_scale", 0.12)
fa = A["ExponentialHeightFog"]; fa.set_actor_location(V(0, 0, 5000), False, False); f = fa.component
f.set_editor_property("fog_height_falloff", 0.25); f.set_editor_property("volumetric_fog_scattering_distribution", 0.6)
f.set_editor_property("volumetric_fog_distance", 15000.0); f.set_editor_property("start_distance", 0.0)
f.set_editor_property("second_fog_data", unreal.ExponentialHeightFogData(fog_density=0.006, fog_height_falloff=0.04, fog_height_offset=6000.0))
vc = A["VolumetricCloud"].get_component_by_class(unreal.VolumetricCloudComponent); vc.set_editor_property("layer_bottom_altitude", 2.6); vc.set_editor_property("layer_height", 3.0)
s = A["PPV_Gameplay"].settings
for k, v in (("override_auto_exposure_min_brightness", True), ("override_auto_exposure_max_brightness", True), ("auto_exposure_min_brightness", 11.4), ("auto_exposure_max_brightness", 12.4),
             ("override_auto_exposure_speed_up", True), ("override_auto_exposure_speed_down", True), ("auto_exposure_speed_up", 0.8), ("auto_exposure_speed_down", 0.8),
             ("override_lumen_final_gather_quality", True), ("lumen_final_gather_quality", 1.5), ("override_lumen_reflection_quality", True), ("lumen_reflection_quality", 1.0),
             ("override_lumen_scene_lighting_quality", True), ("lumen_scene_lighting_quality", 1.0)):
    try: s.set_editor_property(k, v)
    except Exception as e: print("ppv", k, e)
A["PPV_Gameplay"].set_editor_property("settings", s)
# --- 2. lighting manager ---
lm = EAS.spawn_actor_from_object(unreal.load_asset("/Game/HunzaValley/Blueprints/BP_LightingManager"), V(0, 0, 10000)); lm.set_actor_label("LM_LightingManager"); lm.set_folder_path("Lighting")
lm.set_editor_property("Sun", sun); lm.set_editor_property("FogComp", f); lm.set_editor_property("SkyComp", A["SkyLight"].light_component); lm.set_editor_property("Preset", 0)
cdo = unreal.get_default_object(unreal.load_asset("/Game/HunzaValley/Blueprints/BP_LightingManager").generated_class())
i = 0; sun.set_actor_rotation(unreal.Rotator(roll=0, pitch=cdo.get_editor_property("SunPitch")[i], yaw=cdo.get_editor_property("SunYaw")[i]), False)
d.set_intensity(cdo.get_editor_property("SunIntensity")[i]); d.set_light_color(cdo.get_editor_property("SunColor")[i])
A["SkyLight"].light_component.set_intensity(cdo.get_editor_property("SkyIntensity")[i]); f.set_fog_density(cdo.get_editor_property("FogDensity")[i]); f.set_volumetric_fog_extinction_scale(cdo.get_editor_property("VolFogExtinction")[i])
# --- 3. local fog: river (traced centre line), trail, dark valley ---
river = []
for x in range(-940, 1000, 110):
    ys = []
    for y in range(-1000, 1000, 6):
        r = unreal.SystemLibrary.line_trace_single(W, V(x*100, y*100, 40000), V(x*100, y*100, -20000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
        if r and r.to_tuple()[9] and r.to_tuple()[9].get_actor_label() == "Env_River_Main": ys.append((y, r.to_tuple()[4].z/100))
    if ys: river.append((x, sum(v[0] for v in ys)/len(ys), min(v[1] for v in ys)))
print("river pts", len(river), river[:3])
def lfv(label, folder, x, y, z, sc, rad, hgt, alb=(1, 1, 1)):
    a = sp(unreal.LocalFogVolume, label, folder, x, y, z); a.set_actor_scale3d(V(*sc)); c = a.get_component_by_class(unreal.LocalFogVolumeComponent)
    c.set_editor_property("radial_fog_extinction", rad); c.set_editor_property("height_fog_extinction", hgt); c.set_editor_property("fog_albedo", unreal.LinearColor(*alb, 1))
for k, (x, y, z) in enumerate(river): lfv("LFV_River_%02d" % k, "Env/River/Fog", x, y, z + 4, (18, 18, 3.5), 0.10, 0.12)
for k, (x, y) in enumerate([(-520, 120), (-460, 20), (-380, -60), (-300, -100)]): lfv("LFV_Trail_%d" % k, "Env/Trail/Fog", x, y, hv.ground(x, y) + 6, (16, 16, 4), 0.08, 0.06)
for k, (x, y) in enumerate([(600, -40), (640, -160), (680, -290), (730, -400), (785, -528)]): lfv("LFV_Dark_%d" % k, "Env/DarkValley/Fog", x, y, hv.ground(x, y) + 5, (16, 16, 5), 0.16, 0.14, (0.22, 0.18, 0.3))
# --- 4. dark valley post process + faint purple glow ---
pv = sp(unreal.PostProcessVolume, "PPV_DarkValley", "Lighting", 680, -255, 160); pv.set_actor_scale3d(V(140, 315, 100))
pv.set_editor_property("unbound", False); pv.set_editor_property("blend_radius", 3000.0); pv.set_editor_property("priority", 1.0)
ds = pv.settings
for k, v in (("override_color_saturation", True), ("color_saturation", unreal.Vector4(0.45, 0.42, 0.5, 1)), ("override_color_gain", True), ("color_gain", unreal.Vector4(0.8, 0.76, 0.95, 1)),
             ("override_auto_exposure_bias", True), ("auto_exposure_bias", -1.3), ("override_vignette_intensity", True), ("vignette_intensity", 0.6),
             ("override_scene_color_tint", True), ("scene_color_tint", unreal.LinearColor(0.82, 0.78, 0.95, 1))):
    try: ds.set_editor_property(k, v)
    except Exception as e: print("dpp", k, e)
pv.set_editor_property("settings", ds)
for k, (x, y) in enumerate([(590, -10), (630, -120), (665, -240), (700, -350), (760, -470), (783, -528)]):
    a = sp(unreal.PointLight, "PL_DarkGlow_%d" % k, "Env/DarkValley/Lights", x, y, hv.ground(x, y) + 3); c = a.point_light_component
    c.set_intensity(1500.0); c.set_light_color(unreal.LinearColor(0.55, 0.22, 1.0, 1)); c.set_attenuation_radius(2500.0); c.set_cast_shadows(False)
# --- 5. snow + spindrift ---
sb = unreal.load_asset("/Game/EasySnow/Blueprints/BP_EasySnow_Games")
for k, (x, y) in enumerate([(-400, -20), (-300, -60), (335, 105), (560, 50)]):
    a = EAS.spawn_actor_from_object(sb, V(x*100, y*100, (hv.ground(x, y) + 30)*100)); a.set_actor_label("FX_Snow_%d" % k); a.set_folder_path("Env/FX")
ns = unreal.load_asset("/Game/EasySnow/Niagara/N_EasySnow_BP_Game")
for k, (x, y, z) in enumerate([(-700, -700, 420), (650, 750, 420), (950, -850, 430), (-950, 400, 380)]):
    a = sp(unreal.NiagaraActor, "FX_Spindrift_%d" % k, "Env/FX", x, y, z); a.niagara_component.set_asset(ns); a.set_actor_scale3d(V(3, 3, 1.5))
# --- 6. audio zones ---
D = "/Game/HunzaValley/Audio"; AT = unreal.AssetToolsHelpers.get_asset_tools(); ts = []
for n in ("SW_HV_River", "SW_HV_HighWind", "SW_HV_DarkDrone", "SW_HV_Forest", "SW_HV_Village"):
    t = unreal.AssetImportTask(); t.set_editor_property("filename", r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p7/audio/" + n + ".wav"); t.set_editor_property("destination_path", D)
    t.set_editor_property("automated", True); t.set_editor_property("replace_existing", True); t.set_editor_property("save", False); ts.append(t)
AT.import_asset_tasks(ts)
for n in ("SW_HV_River", "SW_HV_HighWind", "SW_HV_DarkDrone", "SW_HV_Forest", "SW_HV_Village"):
    w = unreal.load_asset(D + "/" + n); w.set_editor_property("looping", True); EAL.save_asset(D + "/" + n, only_if_is_dirty=False)
def amb(label, snd, x, y, z, radius, fall, vol, spatial=True):
    a = sp(unreal.AmbientSound, label, "Audio", x, y, z); c = a.audio_component; c.set_sound(unreal.load_asset(snd)); c.set_editor_property("volume_multiplier", vol)
    if spatial:
        st = unreal.SoundAttenuationSettings(); st.set_editor_property("attenuation_shape", unreal.AttenuationShape.SPHERE)
        st.set_editor_property("attenuation_shape_extents", V(radius*100, 0, 0)); st.set_editor_property("falloff_distance", fall*100)
        c.set_editor_property("override_attenuation", True); c.set_editor_property("attenuation_overrides", st)
    else: c.set_editor_property("allow_spatialization", False)
amb("AMB_ValleyWind", "/Game/MainMenu/Audio/SW_MM_WindAmbience", 0, 0, 100, 0, 0, 0.3, False)
for k, (x, y, z) in enumerate(river[::2]): amb("AMB_River_%02d" % k, D + "/SW_HV_River", x, y, z + 2, 25, 70, 0.9)
amb("AMB_Village", D + "/SW_HV_Village", -80, 160, 70, 140, 80, 0.6)
amb("AMB_Forest", D + "/SW_HV_Forest", 19, -230, 140, 160, 80, 0.8)
for k, (x, y) in enumerate([(-450, 40), (-300, -60), (335, 105), (560, 50)]): amb("AMB_HighWind_%d" % k, D + "/SW_HV_HighWind", x, y, hv.ground(x, y) + 5, 80, 90, 0.8)
for k, (x, y) in enumerate([(620, -100), (700, -330), (783, -528)]): amb("AMB_DarkDrone_%d" % k, D + "/SW_HV_DarkDrone", x, y, hv.ground(x, y) + 5, 110, 90, 0.9)
print("saved", hv.save())

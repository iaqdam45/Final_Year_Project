import unreal, time
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
EAL = unreal.EditorAssetLibrary
print("exists?", EAL.does_asset_exist("/Game/Maps/L_HunzaValley"))
import inspect
print(les.new_level.__doc__[:400])

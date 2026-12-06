import unreal
print("save", unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level())
print("dirty pkgs", [p.get_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()])
print("save assets", unreal.EditorAssetLibrary.save_directory("/Game/HunzaValley", only_if_is_dirty=True, recursive=True))

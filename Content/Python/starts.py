import unreal as u
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
for n in ['LastHoller','CopperheadBend','BlackBriarHollow']:
    L.load_level('/Game/BloodFued/'+n)
    for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
        if isinstance(a,u.PlayerStart):
            a.set_editor_property("tags",['BLUE','RED','Player0','Player1','Player2','Player3'])
            u.log("START TAGS "+n+" "+str(a.get_editor_property("tags")))
    u.get_editor_subsystem(u.UnrealEditorSubsystem).set_level_viewport_camera_info(u.Vector(-3820,0,790),u.Rotator(0,-15,0))
    u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),"PATHS BUILD")
    L.save_current_level()


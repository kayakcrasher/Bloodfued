import unreal as u
from pathlib import Path
U=u.get_editor_subsystem(u.UnrealEditorSubsystem)
u._county_test=None
pos=u.Vector(-6860,-3970,179)
rot=u.Rotator(0,6,11)
U.set_level_viewport_camera_info(pos,rot)
out=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'Pine-Rest.png'
u.AutomationLibrary.take_high_res_screenshot(1366,768,str(out),delay=2.0)

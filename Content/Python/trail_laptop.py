"""Project laptop preset. Values also live in Config/DefaultEngine.ini."""
import unreal as u
from pathlib import Path
from configparser import RawConfigParser
def apply():
    path=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_config_dir()))/'DefaultEngine.ini'
    config=RawConfigParser(strict=False,interpolation=None,allow_no_value=True)
    config.optionxform=str
    config.read(path,encoding='utf-8-sig')
    w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
    for key,value in config.items('SystemSettings'):
        u.SystemLibrary.execute_console_command(w,key+' '+value)
apply()

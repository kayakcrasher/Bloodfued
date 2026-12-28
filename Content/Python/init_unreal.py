import unreal as u
from raid import Raid,routes,home
import traceback
state={}
def update(dt):
    worlds=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
    if not worlds:
        state.clear()
        return
    if "LastHoller" in worlds.get_name():
        import royale
        pawn=u.GameplayStatics.get_player_pawn(worlds,0)
        if pawn:
            text=royale.play(u,worlds,pawn,state,dt)
            u.SystemLibrary.print_string(worlds,text,True,False,u.LinearColor(1,.7,.15,1),.15,"Royale")
        return
    name=next((n for n in routes if n in worlds.get_name()),None)
    if not name:return
    pawn=u.GameplayStatics.get_player_pawn(worlds,0)
    if not pawn:return
    if 'raid' not in state:state['raid']=Raid(name)
    r=state['raid']
    pos=pawn.get_actor_location()
    msg=r.step(pos.x,pos.y,dt)
    if __import__("os").path.isfile(u.Paths.project_saved_dir()+"RaidTest.flag"):
        import raid_test
        raid_test.drive(u,pawn,r,msg)
    c=u.LinearColor(1,.72,.12,1)
    u.SystemLibrary.print_string(worlds,msg,True,False,c,.15,'BloodFued')
    if not r.result:
        for x,y in r.left or [home]:
            u.SystemLibrary.draw_debug_line(worlds,u.Vector(x,y,160),u.Vector(x,y,950),c if r.left else u.LinearColor(.1,1,.25,1),0,6)
def tick(dt):
    try:
        update(dt)
    except Exception:
        u.unregister_slate_post_tick_callback(handle)
        u.log_error(traceback.format_exc())
handle=u.register_slate_post_tick_callback(tick)

import sawmill  # Independent Sawmill Run mission callback
import county  # Rattlesnake County battle royale

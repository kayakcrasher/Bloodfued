import unreal as u
from payroll import Job,PANEL,SAFE,TRUCK
import traceback
job=None
last=None
def run(dt):
    global job,last
    w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
    if not w or 'SawmillRun' not in w.get_name():
        job=last=None
        return
    pawn=u.GameplayStatics.get_player_pawn(w,0)
    if not pawn:return
    if job is None:job=Job()
    now=u.GameplayStatics.get_time_seconds(w)
    p=pawn.get_actor_location()
    msg=job.step(p.x,p.y,0 if last is None else max(0,now-last))
    last=now
    gold=u.LinearColor(1,.7,.09,1)
    blue=u.LinearColor(.03,.65,1,1)
    green=u.LinearColor(.2,1,.24,1)
    u.SystemLibrary.print_string(w,'SAWMILL  /  '+msg,True,False,gold,.5,'Payroll')
    def beacon(pt,c):
        x,y=pt
        u.SystemLibrary.draw_debug_line(w,u.Vector(x,y,125),u.Vector(x,y,820),c,0,10)
    if job.result:
        if not u.GameplayStatics.is_game_paused(w):
            u.log('SAWMILL '+msg)
            u.GameplayStatics.set_game_paused(w,True)
    elif job.cash:beacon(TRUCK,green)
    else:
        beacon(SAFE,gold)
        if not job.quiet:beacon(PANEL,blue)
    if getattr(u,'_mill_drive',None):u._mill_drive(pawn,job,msg)
def tick(dt):
    try:run(dt)
    except Exception:
        u.unregister_slate_post_tick_callback(handle)
        u.log_error(traceback.format_exc())
handle=u.register_slate_post_tick_callback(tick)

"""Run py match_test.py, then Play on the Trail map. Never changes match rules."""
import unreal as u,county,time,traceback,csv
from math import hypot
from pathlib import Path
def arm():
    frames=[]
    points=[(-3650,-3900),(-3000,-1700),(0,0)]
    state=dict(next=0,fire=False,combat=0,target=None,hits=0,taken=0,bursts=0,alive=0)
    def damage(actor,amount,damage_type,instigator,causer):
        state['combat']=time.perf_counter()+1
        state['taken' if actor==state.get('player') else 'hits']+=1
    def finish():
        u.unregister_slate_post_tick_callback(u._match_handle)
        u._match_handle=None
        if not frames:return
        path=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()))/time.strftime('Match-%H%M%S.csv')
        with path.open('w',newline='') as f:
            out=csv.writer(f)
            out.writerow(['seconds','ms','combat','alive','x','y','hits','taken','firing'])
            out.writerows(frames)
        for name,ts in [('round',[r[1] for r in frames]),('combat',[r[1] for r in frames if r[2]])]:
            if not ts:continue
            ts.sort()
            n=len(ts)
            u.log(f'MATCH {name} n={n} fps={1000*n/sum(ts):.2f} p95={ts[int(n*.95)]:.2f} p99={ts[int(n*.99)]:.2f} max={ts[-1]:.2f} under33={sum(t<=1000/30 for t in ts)/n:.2%} file={path.name}')
    def test():
        now=time.perf_counter()
        s=county.state
        if not s:
            if frames:finish()
            return
        g=s['game']
        actors=s['actors']
        if 'player' not in state:
            p=state['player']=actors['you']
            state['last']=now
            for a in actors.values():a.on_take_any_damage.add_callable(damage)
            u.log('MATCH armed')
            return
        p=state['player']
        ms=1000*(now-state['last'])
        state['last']=now
        v=p.get_actor_location() if u.SystemLibrary.is_valid(p) else u.Vector()
        frames.append((round(g.t,4),round(ms,3),int(now<state['combat']),g.alive,round(v.x),round(v.y),state['hits'],state['taken'],int(state['fire'])))
        if ms>70 or g.alive!=state['alive'] or len(frames)%600==0 or g.result:
            state['alive']=g.alive
            u.log(f"MATCH t={g.t:.2f} ms={ms:.1f} pos={v.x:.0f},{v.y:.0f} alive={g.alive} hits={state['hits']} taken={state['taken']} bursts={state['bursts']} {g.result}")
        if g.result:
            finish()
            return
        if points:
            x,y=points[0]
            d=hypot(x-v.x,y-v.y)
            if d<135:points.pop(0)
            else:p.add_movement_input(u.Vector((x-v.x)/d,(y-v.y)/d,0),1,True)
        if g.t<state['next']:return
        state['next']=g.t+.10
        controller=p.get_controller()
        gun=p.get_editor_property('Current Weapon')
        if not gun or not controller:return
        targets=sorted((a for a in actors.values() if a!=p),key=lambda a:p.get_distance_to(a))
        target=next((a for a in targets if p.get_distance_to(a)<6500 and controller.line_of_sight_to(a)),None)
        if target:
            aim=u.MathLibrary.find_look_at_rotation(p.get_actor_location()+u.Vector(0,0,60),target.get_actor_location()+u.Vector(0,0,14))
            controller.set_control_rotation(aim)
        fire=bool(target and g.t%1.6<1.25)
        if fire!=state['fire']:
            gun.call_method('Start Firing' if fire else 'Stop Firing')
            state['fire']=fire
            if fire:state['bursts']+=1
    def tick(dt):
        try:test()
        except Exception:
            u.log_error(traceback.format_exc())
            finish()
    if getattr(u,'_match_handle',None):u.unregister_slate_post_tick_callback(u._match_handle)
    u._match_handle=u.register_slate_post_tick_callback(tick)
arm()

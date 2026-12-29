import unreal as u
from math import hypot
from county_rules import PARK,FUEL,site
from time import perf_counter
import runpy
runpy.run_path(u.Paths.convert_relative_path_to_full(u.Paths.project_content_dir())+'Python/trail_laptop.py')
def arm():
    pts=[PARK,FUEL]
    times=[]
    def drive(p,g):
        v=p.get_actor_location()
        x,y=pts[0]
        if len(pts)==1:times.append(perf_counter())
        if hypot(x-v.x,y-v.y)<175:
            times.append(perf_counter()) if len(pts)==2 else None
            pts.pop(0)
            if not pts:
                u._county_test=None
                dt=sorted(1000*(b-a) for a,b in zip(times,times[1:]))
                u.log(f'ROAD frames={len(dt)} fps={1000*len(dt)/sum(dt):.2f} median={dt[len(dt)//2]:.2f} p95={dt[int(len(dt)*.95)]:.2f} p99={dt[int(len(dt)*.99)]:.2f} worst={dt[-1]:.2f} under33={sum(t<=1000/30 for t in dt)/len(dt):.1%}')
            try:u.log('ROAD '+site(x,y)+' equipped '+str(p.get_editor_property('Current Weapon')))
            except Exception as err:u.log_warning(str(err))
            return
        p.add_movement_input(u.Vector((x-v.x)/hypot(x-v.x,y-v.y),(y-v.y)/hypot(x-v.x,y-v.y),0),1,True)
    u._county_test=drive
arm()

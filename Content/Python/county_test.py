import unreal as u
from math import hypot
from county_rules import PARK,STILL,FUEL,HUB,site
pts=[PARK,FUEL,STILL,HUB]
def drive(p,g):
    v=p.get_actor_location()
    x,y=pts[0]
    d=hypot(x-v.x,y-v.y)
    if d<175:
        u.log(f'COUNTY visited {site(x,y)} at {g.t:.1f}s, {g.alive} alive, storm {g.hp["you"]:.0f}')
        pts.pop(0)
        if not pts:u._county_test=None
        return
    p.add_movement_input(u.Vector((x-v.x)/d,(y-v.y)/d,0),1,True)
u._county_test=drive

import unreal as u
from math import hypot
points=[(-3560,0),(-2700,1100),(-2500,1450),(-1950,880),(-1690,0),(2700,0),(3050,550),(2700,0),(-3950,0)]
if getattr(u,'_mill_fast',False):points=points[:1]+points[5:]
def drive(pawn,j,msg):
    if j.result:
        u._mill_drive=None
        return
    p=pawn.get_actor_location()
    x,y=points[0]
    d=hypot(x-p.x,y-p.y)
    if d<165:
        if (x==3050 and not j.cash) or len(points)==1:return
        u.log('SAWMILL waypoint '+str(points.pop(0))+' '+msg)
        return
    pawn.add_movement_input(u.Vector((x-p.x)/d,(y-p.y)/d,0),1,True)
u._mill_drive=drive


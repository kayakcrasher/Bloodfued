import math
points=[(-3600,0),(-2500,1450),(-1950,250),(400,-1550),(650,-400),(3050,550),(2200,0),(-3900,0)]
last=None
def drive(u,pawn,r,msg):
    global last
    if msg!=last:
        u.log('RAID TEST '+msg)
        last=msg
    if not points or r.result:return
    p=pawn.get_actor_location()
    x,y=points[0]
    dx,dy=x-p.x,y-p.y
    d=math.hypot(dx,dy)
    if d<170:
        points.pop(0)
        return
    pawn.add_movement_input(u.Vector(dx/d,dy/d,0),1,True)



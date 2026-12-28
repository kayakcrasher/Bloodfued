from math import hypot
routes = {
    "BlackBriarHollow": [(-2500,1450),(400,-1550),(3050,550)],
    "CopperheadBend": [(-1800,-2050),(1600,1900),(3200,-1400)]
}
home=(-4000,0)
class Raid:
    def __init__(self,name):
        self.left=routes[name].copy()
        self.time=180
        self.result=''
    def step(self,x,y,dt):
        if self.result: return self.result
        self.time-=dt
        dist=lambda p:hypot(x-p[0],y-p[1])
        if self.time<=0: self.result='TIME UP'
        elif self.left:
            closest=min(self.left,key=dist)
            if dist(closest)<210: self.left.remove(closest)
        elif dist(home)<320: self.result='HAUL SECURED'
        if self.result: return self.result
        target=min(self.left or [home],key=dist)
        task='Recover gold crates' if self.left else 'Return to green truck'
        return f'BLOOD FUED   /   {task}   {3-len(self.left)}/3   |   {dist(target)/100:.0f} m   |   {int(self.time)} s'

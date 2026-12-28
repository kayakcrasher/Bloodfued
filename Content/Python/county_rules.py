from math import hypot
PARK=(-6800,-3900)
FUEL=(6800,-3900)
STILL=(0,6300)
HUB=(0,0)
SITES={'Pine Rest':PARK,'Last Stop Gas':FUEL,'Copper Run':STILL,'Crossroads':HUB}
BOTS=[(-8450,-5750),(-6050,-5650),(-5400,-2150),(8700,-5350),(5150,-5850),(7350,-1850),(-2150,6850),(2250,7300),(1450,5000),(-1200,1100),(1800,-1200)]
LOOT=[(-8050,-3900,'Rifle'),(-6600,-2550,'Pistol'),(-6000,-4550,'Rifle'),(5900,-3900,'Rifle'),(7800,-3400,'GrenadeLauncher'),(6470,-5400,'Pistol'),(0,6000,'Rifle'),(-1550,5650,'GrenadeLauncher'),(2100,6150,'Pistol'),(0,-300,'Rifle'),(-3400,1200,'Rifle'),(3400,1200,'Rifle')]
def site(x,y):
    label=min(SITES,key=lambda k:hypot(x-SITES[k][0],y-SITES[k][1]))
    a,b=SITES[label]
    return label if hypot(x-a,y-b)<2450 else 'County road'
class Round:
    def __init__(self):
        self.t=0
        self.hp={}
        self.out=set()
        self.result=''
        self.radius=13000
    def step(self,positions,dt):
        if self.result:return []
        self.t+=dt
        # First collapse, regroup, final collapse
        self.radius=max(0,13000-100*min(80,max(0,self.t-45))-80*max(0,self.t-140))
        dead=[]
        for k,(x,y) in positions.items():
            if k in self.out:continue
            hp=self.hp.setdefault(k,100)
            if hypot(x,y)>self.radius or self.radius==0:
                self.hp[k]=max(0,hp-dt*(12 if self.t<140 else 20))
                if self.hp[k]<=0:
                    dead.append(k)
                    self.out.add(k)
        live=set(positions)-self.out
        self.alive=len(live)
        if 'you' not in live:self.result='ELIMINATED'
        elif self.alive==1:self.result='LAST ONE STANDING'
        return dead

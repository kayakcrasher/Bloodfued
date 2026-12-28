from math import hypot, sin, cos, tau
class Circle:
    def __init__(self):
        self.elapsed=0
        self.hp={}
        self.result=''
    def advance(self,actors,dt):
        if self.result:return []
        self.elapsed+=dt
        self.radius=max(0,4800-max(0,self.elapsed-20)*40)
        dead=[]
        for key,(x,y) in actors.items():
            hp=self.hp.setdefault(key,100)
            if hypot(x,y)>self.radius or self.elapsed>=140:
                self.hp[key]=max(0,hp-dt*(10 if self.elapsed<140 else 25))
            if self.hp[key]<=0:dead.append(key)
        self.alive=len(actors)-len(dead)
        if 'you' in dead or 'you' not in actors:self.result='ELIMINATED'
        elif self.alive==1:self.result='LAST ONE STANDING'
        return dead

def play(u,w,pawn,state,dt):
    g=u.GameplayStatics
    if 'circle' not in state:
        cls=u.load_class(None,'/Game/Variant_Shooter/Blueprints/AI/BP_ShooterNPC.BP_ShooterNPC_C')
        bots=g.get_all_actors_of_class(w,cls)
        if not bots:return 'Waiting for rivals'
        state.update(circle=Circle(),actors={'you':pawn,**{a.get_name():a for a in bots}})
    c=state['circle']
    if c.result:return c.result
    actors=state['actors']
    positions={}
    for k,a in list(actors.items()):
        if not u.SystemLibrary.is_valid(a) or (k=='you' and a!=pawn):
            del actors[k]
            continue
        p=a.get_actor_location()
        positions[k]=(p.x,p.y)
    for k in c.advance(positions,dt):
        a=actors.pop(k)
        if k!='you':a.destroy_actor()
    if c.result:g.set_game_paused(w,True)
    color=u.LinearColor(1,.13,.04,1)
    def point(i):return u.Vector(c.radius*cos(tau*i/48),c.radius*sin(tau*i/48),90)
    for i in range(48):
        u.SystemLibrary.draw_debug_line(w,point(i),point(i+1),color,0,10)
    p=pawn.get_actor_location()
    warning='MOVE IN' if hypot(p.x,p.y)>c.radius else 'SAFE'
    return c.result or f'LAST HOLLER   |   {c.alive} alive   |   Ring {c.radius/100:.0f} m   |   {warning}   |   Storm HP {c.hp["you"]:.0f}'


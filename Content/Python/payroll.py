from math import hypot
PANEL=(-2500,1450)
SAFE=(3050,550)
TRUCK=(-3950,0)
class Job:
    def __init__(self):
        self.quiet=False
        self.cash=False
        self.left=150.
        self.hold=0.
        self.result=''
    def step(self,x,y,dt):
        if self.result:return self.result
        self.left=max(0,self.left-dt)
        distance=lambda p:hypot(x-p[0],y-p[1])
        if not self.left:
            self.result='PAYROLL LOST  /  Time expired'
        elif not self.cash:
            if distance(PANEL)<225:self.quiet=True
            if distance(SAFE)<240:
                self.hold+=dt
                if self.hold>=2:
                    self.cash=True
                    self.left=min(self.left,65 if self.quiet else 28)
                    self.hold=0
            else:self.hold=0
        else:
            self.hold=self.hold+dt if distance(TRUCK)<300 else 0
            if self.hold>=3:
                self.result='PAYROLL SECURED  /  '+('Silent run' if self.quiet else 'Hot getaway')
        if self.result:return self.result
        if self.hold:
            task='Loading truck' if self.cash else 'Opening safe'
            return f'{task}  {self.hold:.1f} / {3 if self.cash else 2}s   |   Stay close'
        if self.cash:
            task='Alarm off' if self.quiet else 'ALARM'
            return f'{task}  /  Green truck {distance(TRUCK)/100:.0f} m  /  {self.left:.0f}s'
        option='Alarm disabled' if self.quiet else f'Blue fuse box {distance(PANEL)/100:.0f} m (+37s escape limit)'
        return f'Gold safe {distance(SAFE)/100:.0f} m   |   {option}   |   {self.left:.0f}s'

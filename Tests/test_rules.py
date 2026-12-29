import sys,itertools,pathlib
p=pathlib.Path('Content/Python')
sys.path.insert(0,str(p.resolve()))
for f in p.glob('*.py'):compile(f.read_text(),str(f),'exec')
from raid import *
from royale import Circle
for n in routes:
 for seq in itertools.permutations(routes[n]):
  r=Raid(n)
  for pt in seq:r.step(*pt,10)
  assert r.step(*home,10)=='HAUL SECURED'
  assert Raid(n).step(*home,180)=='TIME UP'
 print(n,'passed')
for fps in (10,30,60):
 for k in ('you','bot'):
  a={'you':(0,0),'bot':(0,0)}
  a[k]=(4000,0)
  c=Circle()
  for i in range(55*fps):
   dead=c.advance(a,1/fps)
   if i==19*fps:assert c.radius==4800
   if dead:break
  assert dead==[k] and abs(c.elapsed-50)<.2
  assert c.result==('ELIMINATED' if k=='you' else 'LAST ONE STANDING')
 print('Storm passed at',fps)

# Sawmill Run: payroll heist
from payroll import Job,PANEL,SAFE,TRUCK
def hold(j,pt,secs,fps):
 t=0
 while t<secs+2/fps:
  msg=j.step(*pt,1/fps);t+=1/fps
  if j.result or (pt==SAFE and j.cash) or (pt==TRUCK and j.result):break
 return msg,t
for fps in (10,30,60):
 # Silent run: fuse box, safe, truck
 j=Job();j.step(*PANEL,1/fps);assert j.quiet
 _,t=hold(j,SAFE,2,fps);assert j.cash and abs(t-2)<=2/fps
 assert abs(j.left-65)<=2/fps
 msg,t=hold(j,TRUCK,3,fps);assert msg=='PAYROLL SECURED  /  Silent run' and abs(t-3)<=2/fps
 # Hot getaway: straight to the safe, 28 s to escape
 j=Job();hold(j,SAFE,2,fps);assert j.cash and not j.quiet and j.left==28
 assert hold(j,TRUCK,3,fps)[0]=='PAYROLL SECURED  /  Hot getaway'
 # Loitering after the alarm runs out the escape clock
 j=Job();hold(j,SAFE,2,fps)
 for i in range(29*fps):msg=j.step(0,0,1/fps)
 assert msg=='PAYROLL LOST  /  Time expired'
 # Silent run keeps the truck reachable after 30 s
 j=Job();j.step(*PANEL,1/fps);hold(j,SAFE,2,fps)
 for i in range(30*fps):j.step(0,0,1/fps)
 assert hold(j,TRUCK,3,fps)[0]=='PAYROLL SECURED  /  Silent run'
 # Stepping off the safe resets the hold
 j=Job()
 for i in range(int(1.5*fps)):j.step(*SAFE,1/fps)
 j.step(0,0,1/fps);assert j.hold==0 and not j.cash
 # The whole job times out at 150 s
 j=Job()
 for i in range(151*fps):msg=j.step(0,0,1/fps)
 assert msg=='PAYROLL LOST  /  Time expired' and j.step(*TRUCK,1)==msg
 print('Sawmill passed at',fps)

# Rattlesnake County: battle royale storm
from county_rules import Round,site,SITES
for name,(x,y) in SITES.items():assert site(x,y)==name
assert site(20000,20000)=='County road'
for fps in (10,30,60):
 g=Round();t=0
 while t<202.5-1/fps:
  g.step({'you':(0,0),'bot':(0,0)},1/fps);t+=1/fps
  if abs(t-40)<.5/fps:assert g.radius==13000
  if abs(t-130)<.5/fps:assert abs(g.radius-5000)<1
  if abs(t-170)<.5/fps:assert abs(g.radius-2600)<1
 for k in ('you','bot'):
  g=Round();a={'you':(0,0),'bot':(0,0)};a[k]=(6000,0);dead=[]
  while not dead:dead=g.step(a,1/fps)
  # Ring reaches 6000 at 115 s, then 100 HP at 12 HP/s
  assert dead==[k] and abs(g.t-(115+100/12))<=2/fps
  assert g.result==('ELIMINATED' if k=='you' else 'LAST ONE STANDING')
 # Damage pauses inside the ring and HP carries over
 g=Round();g.t=114;g.step({'you':(0,0),'bot':(6000,0)},0)
 for i in range(5*fps):g.step({'you':(0,0),'bot':(9000,0)},1/fps)
 hp=g.hp['bot'];assert 30<hp<45
 for i in range(5*fps):g.step({'you':(0,0),'bot':(0,0)},1/fps)
 assert g.hp['bot']==hp
 print('County passed at',fps)

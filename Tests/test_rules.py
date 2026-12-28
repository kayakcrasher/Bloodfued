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

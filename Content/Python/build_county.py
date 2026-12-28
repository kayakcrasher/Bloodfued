import unreal as u
from math import atan2,degrees,hypot,sin,cos,tau
import random
import county
from county_rules import PARK,FUEL,STILL,HUB,LOOT,BOTS
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
A=u.get_editor_subsystem(u.EditorActorSubsystem)
U=u.get_editor_subsystem(u.UnrealEditorSubsystem)
E=u.EditorAssetLibrary
V=u.Vector
root='/Game/BloodFued/'
path=root+'RattlesnakeCounty'
bp='/Game/Variant_Shooter/Blueprints/'
geo={k:u.load_asset('/Engine/BasicShapes/'+k) for k in ['Cube','Cylinder','Cone','Sphere']}
m={k:u.load_asset(root+'MI_'+k) for k in 'rock tin rust pine gold soil wood green water'.split()}
rng=random.Random(342)
group='Ground'
def actor(cls,x,y,z,r=(0,0,0)):
    a=A.spawn_actor_from_class(cls,V(x,y,z),u.Rotator(*r))
    a.set_folder_path('County/'+group)
    return a
def box(k,x,y,z,w,d,h,mesh='Cube',r=(0,0,0),solid=True):
    a=actor(u.StaticMeshActor,x,y,z,r)
    c=a.get_component_by_class(u.StaticMeshComponent)
    c.set_static_mesh(geo[mesh])
    c.set_material(0,m[k])
    a.set_actor_scale3d(V(w/100,d/100,h/100))
    if not solid:a.set_actor_enable_collision(False)
    return a
def cyl(k,x,y,z,w,h):
    return box(k,x,y,z,w,w,h,'Cylinder')
def sign(text,x,y,z,yaw,size):
    a=actor(u.TextRenderActor,x,y,z,(0,0,yaw))
    c=a.get_component_by_class(u.TextRenderComponent)
    c.set_text(text)
    c.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
    c.set_world_size(size)
    c.set_text_render_color(u.Color(255,234,170,255))
def road(a,b,outer):
    x,y=a
    dx,dy=b[0]-x,b[1]-y
    length=hypot(dx,dy)
    r=(0,0,degrees(atan2(dy,dx)))
    box('tin' if outer else 'wood',x+dx/2,y+dy/2,1 if outer else .3,length,750 if outer else 540,2,r=r,solid=False)
    if outer:
        for i in range(1,int(length/680)):
            t=i*680/length
            box('gold',x+t*dx,y+t*dy,3,235,13,1,r=r,solid=False)
    for j in range(1,5):
        t=j/5
        s=(-1)**j
        xx=x+t*dx-s*dy*625/length
        yy=y+t*dy+s*dx*625/length
        box('rock',xx,yy,42,355,180,155,'Sphere')
        box('pine',xx+80,yy,255,305,305,690,'Cone')
def trailer(x,y,s,k):
    box('tin',x,y,48,1250,320,84)
    box('rock',x,y,205,1370,367,280)
    box(k,x,y,137,1376,374,47)
    box('tin',x,y,354,1420,405,27)
    box(k,x,y,374,1390,388,14)
    for dx in [-490,-275,360,535]:
        box('tin',x+dx,y+s*189,237,135,15,116)
        box('water',x+dx,y+s*199,237,113,8,93)
        box('rock',x+dx,y+s*205,237,7,6,95)
    box(k,x+66,y+s*192,183,140,20,229)
    box('tin',x+66,y+s*204,248,80,10,56)
    for i in range(3):box('wood',x+66,y+s*(228+47*i),11*(3-i),190,48,22*(3-i))
    box(k,x+66,y+s*300,305,420,248,15,r=(s*9,0,0))
    for dx in (-123,255):box('tin',x+dx,y+s*400,142,10,10,284)
    box('tin',x-360,y,411,159,135,65)
    for dx in (-230,-85):box('tin',x+dx,y+s*164,47,96,96,35,'Cylinder',(90,0,0))
def drum(x,y):
    cyl('rust',x,y,58,83,116)
    for z in (23,90):cyl('tin',x,y,z,85,6)
def park():
    global group
    group='Pine Rest'
    for x,y,s,k in [(-8150,-5140,1,'water'),(-6120,-5240,1,'rust'),(-8480,-2500,-1,'gold'),(-6480,-1740,-1,'pine'),(-4620,-5050,1,'water')]:
        trailer(x,y,s,k)
    for x in (-7520,-5670):
        for i in range(5):box('wood',x+i*70,-3090,68,64,18,136)
        box('soil',x+140,-3090,66,380,26,17)
    for x in (-7200,-6640):box('wood',x,-4480,196,23,23,392)
    box('pine',-6920,-4480,320,618,42,145)
    sign('PINE REST',-6920,-4456,281,90,88)
    for x in (-7800,-5670,-5170):drum(x,-4510)
def distillery():
    global group
    group='Copper Run'
    x,y=0,6720
    for s in (-1,1):
        for dx in (-1090,1090):
            box('wood',dx,y+s*660,340,44,44,680)
        box('rust',0,y+s*382,785,2410,822,38,r=(s*19,0,0))
        box('wood',0,y+s*666,642,2370,48,90)
        box('wood',s*1080,y+260,190,42,775,380)
        box('tin',s*780,y+200,130,390,440,260)
        box('rust',s*780,y+200,374,365,365,360,'Sphere')
        cyl('gold',s*780,y+200,574,70,160)
        box('gold',s*580,y+200,630,416,47,47)
        cyl('gold',s*380,y+200,516,52,244)
        cyl('wood',s*380,y+200,185,196,370)
        for z in (53,300):cyl('tin',s*380,y+200,z,205,19)
    box('soil',0,7420,279,2200,43,560)
    box('tin',0,6010,645,1160,42,165)
    sign('COPPER RUN',0,5983,594,-90,105)
    for x in (-1810,1810):
        cyl('rock',x,7400,531,609,1062)
        box('tin',x,7400,1172,678,678,227,'Cone')
        for z in (80,500,1015):cyl('rust',x,7400,z,633,33)
        for i in range(4):
            cyl('wood',x+i*121-180,6600,81,113,162)
            for z in (32,129):cyl('tin',x+i*121-180,6600,z,117,11)
    cyl('rust',-930,7640,760,186,1520)
    for z in (1200,1420):cyl('tin',-930,7640,z,196,81)
def gas():
    global group
    group='Last Stop'
    box('rock',6880,-4680,2,3730,2860,5,solid=False)
    box('wood',6900,-6040,240,2340,805,480)
    box('rust',6900,-6040,492,2470,896,75)
    for x in (6070,6640,7780):
        box('tin',x,-5630,242,470,32,241)
        for i in (-1,0,1):box('soil',x,-5607,246+i*63,485,18,35,r=(0,8*i,0))
    box('pine',7170,-5620,165,208,32,321)
    for x in (6150,7410):
        box('rust',x,-4740,318,52,52,636)
        box('rock',x,-4740,13,659,210,26)
        for dx in (-193,193):
            box('rust',x+dx,-4740,103,104,95,169)
            box('rock',x+dx,-4740,207,129,109,103)
            box('tin',x+dx,-4681,215,96,13,60)
            box('tin',x+dx+68,-4740,147,13,20,165)
    box('tin',6790,-4650,628,2550,1190,66)
    box('rust',6790,-4650,682,2580,1220,78)
    box('gold',6790,-4650,732,2585,1225,22)
    sign('LAST STOP',6790,-4036,648,90,70)
    box('tin',5090,-4640,540,48,48,1080)
    for z,k in [(1000,'rust'),(776,'tin')]:box(k,5090,-4640,z,56,530,206)
    sign('GAS',5058,-4640,933,180,149)
    sign('CLOSED',5058,-4640,733,180,92)
    for i in range(3):drum(8160,-5010+i*115)
    for dx in (-202,202):
        for dy in (-103,103):box('tin',8660+dx,-3850+dy,49,112,112,42,'Cylinder',(90,0,0))
    box('rust',8660,-3850,113,613,207,110)
    box('soil',8750,-3850,216,261,200,112)
    box('tin',8750,-3850,229,189,212,56)
    box('rust',8750,-3850,282,285,216,25)

def build():
    global group
    if E.does_asset_exist(path):
        L.load_level(path)
        return
    if not L.new_level(path):raise RuntimeError('Cannot create level')
    sun=actor(u.DirectionalLight,0,0,3400,(0,-31,-47))
    sun.get_component_by_class(u.DirectionalLightComponent).set_intensity(4.0)
    actor(u.SkyAtmosphere,0,0,0)
    actor(u.SkyLight,0,0,1600)
    actor(u.ExponentialHeightFog,0,0,0)
    box('soil',0,0,-60,22000,18000,120)
    for a,b in [(PARK,FUEL),(FUEL,STILL),(STILL,PARK)]:
        road(a,b,True)
        road(a,HUB,False)
    group='Ridges'
    for s in (-1,1):
        box('rock',s*10980,0,215,90,18000,430)
        box('rock',0,s*8980,215,22000,90,430)
        for i in range(15):
            for x,y in [(s*12200,(i-7)*1410),((i-7)*1680,s*10480)]:
                box('pine',x,y,-550,3850,3850,rng.randint(5000,9700),'Sphere')
                for k in (-1,1):
                    xx=x*.834+k*351
                    yy=y*.845+k*321
                    box('pine',xx,yy,620,735,735,rng.randint(1400,2500),'Cone')
    for x,y in [(-4000,-1300),(4000,-1300),(-2200,-6900),(2200,-6900),(-6500,2700),(6500,2700),(-4350,6600),(4390,6600),(-1880,1900),(1880,1900)]:
        for i in range(7):
            xx=x+rng.randint(-650,650)
            yy=y+rng.randint(-480,480)
            cyl('wood',xx,yy,175,55,350)
            box('pine',xx,yy,530,465,465,rng.randint(720,1170),'Cone')
    group='Crossroads'
    for s in (-1,1):
        for j in (-1,1):
            box('wood',s*790,j*825,72,316,235,144)
            box('wood',s*842,j*826,201,146,166,117)
            for dx in (-90,90):box('tin',s*790+dx,j*825,73,16,240,149)
    park()
    distillery()
    gas()
    group='Match'
    start=actor(u.PlayerStart,-8280,-3900,118)
    start.set_editor_property('tags',['BLUE','RED','Player0','Player1','Player2','Player3'])
    pickup=E.load_blueprint_class(bp+'Pickups/BP_ShooterPickup')
    table=u.load_asset(bp+'Pickups/DT_WeaponList')
    for x,y,key in LOOT:
        row=u.DataTableRowHandle()
        row.set_editor_property('data_table',table)
        row.set_editor_property('row_name',key)
        actor(pickup,x,y,92).set_editor_property('Weapon Type',row)
    bot=E.load_blueprint_class(bp+'AI/BP_ShooterNPC')
    for x,y in BOTS:actor(bot,x,y,115)
    actor(u.NavMeshBoundsVolume,0,0,215).set_actor_scale3d(V(113,94,8))
    U.set_level_viewport_camera_info(V(-10400,-4950,1020),u.Rotator(0,-14,16))
    u.SystemLibrary.execute_console_command(U.get_editor_world(),'PATHS BUILD')
    if not L.save_current_level():raise RuntimeError('Save failed')
    u.log('COUNTY SAVED '+str(len(A.get_all_level_actors())))
build()

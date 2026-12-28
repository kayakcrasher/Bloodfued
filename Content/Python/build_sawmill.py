import unreal as u
import random
import sawmill
A=u.get_editor_subsystem(u.EditorActorSubsystem)
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
E=u.EditorAssetLibrary
V=u.Vector
root='/Game/BloodFued/'
target=root+'SawmillRun'
m={k:u.load_asset(root+'MI_'+k) for k in 'rock tin rust pine gold soil wood green water'.split()}
geo={k:u.load_asset('/Engine/BasicShapes/'+k) for k in ['Cube','Cylinder','Cone','Sphere']}
def part(k,x,y,z,a,b,h,mesh='Cube',rot=(0,0,0),group='Yard'):
    obj=A.spawn_actor_from_class(u.StaticMeshActor,V(x,y,z),u.Rotator(*rot))
    c=obj.get_component_by_class(u.StaticMeshComponent)
    c.set_static_mesh(geo[mesh])
    c.set_material(0,m[k])
    obj.set_actor_scale3d(V(a/100,b/100,h/100))
    obj.set_folder_path('Sawmill/'+group)
    return obj
def logs(x,y,n):
    for level in range(n):
        for i in range(n-level):
            yy=y+(i-(n-level-1)/2)*49
            part('soil' if i%2 else 'wood',x,yy,26+level*43,48,48,470+i*12,'Cylinder',(0,90,0),'Log decks')
    for dx in (-175,175):
        for s in (-1,1):part('tin',x+dx,y+s*(n*25+6),54,14,14,108)
def tower(x,y):
    for a in (-170,170):
        for b in (-170,170):
            part('tin',x+a,y+b,410,32,32,820)
        for r in (-23,23):part('rust',x+a,y,409,16,20,857,rot=(r,0,0))
    part('wood',x,y,825,520,520,34)
    part('rust',x,y,1080,465,465,485,'Cylinder')
    for z in (875,1000,1220,1310):part('tin',x,y,z,481,481,23,'Cylinder')
    part('tin',x,y,1425,550,550,210,'Cone')
    for i in range(14):part('rock',x-247,y,50+i*56,14,84,10)
    for j in (-42,42):part('rock',x-247,y+j,415,14,12,830)
def shed(x,y):
    for s in (-1,1):
        for dx in (-630,0,630):
            part('wood',x+dx,y+s*400,240,35,35,480)
        part('wood',x,y+s*400,465,1410,36,42)
        part('tin',x,y+s*235,525,1450,510,20,rot=(s*16,0,0))
        for i in range(-3,4):
            part('rock',x+i*216,y+s*235,537,9,511,9,rot=(s*16,0,0))
    for dx in (-630,0,630):part('rust',x+dx,y,450,29,850,28)
    part('wood',x+660,y,150,28,350,300)
def build():
    if E.does_asset_exist(target):
        L.load_level(target)
        return
    elif not E.duplicate_asset(root+'BlackBriarHollow',target):raise RuntimeError('Duplicate failed')
    E.save_asset(target)
    if not L.load_level(target):raise RuntimeError('Load failed')
    for a in A.get_all_level_actors():
        p=a.get_actor_location()
        if abs(p.z-55)<1 and p.x<1000 and abs(p.y)>1300 and a.get_actor_label().startswith('gold'):
            a.get_component_by_class(u.StaticMeshComponent).set_material(0,m['water' if p.x<0 else 'rust'])
    tower(-2500,2050)
    shed(3000,620)
    for x,y,n in [(-2100,-410,3),(-810,470,4),(340,-480,3),(1500,535,3),(2350,-520,4),(2740,1160,3),(1050,2040,3),(-400,-2110,3)]:
        logs(x,y,n)
    for x in [-3250,-1750,-250,1250,2750,4250]:
        y=-700
        part('wood',x,y,390,28,28,780,'Cylinder')
        part('tin',x,y,700,23,230,18)
        if x<4250:
            for off in (-90,90):
                for j in (-1,1):part('tin',x+750+j*375,y+off,681,754,5,5,rot=(0,j*4,0))
    for x in (-1200,1800):
        for y in (-148,148):part('soil',x,y,3,2690,42,2)
    for x,y in [(-2600,-610),(-1200,990),(1810,-440),(2160,1350),(3250,-850)]:
        for dx in (-44,44):
            part('rust',x+dx,y,54,78,78,108,'Cylinder')
            for z in (20,85):part('tin',x+dx,y,z,81,81,6,'Cylinder')
    rng=random.Random(421)
    for s in (-1,1):
        for i in range(16):
            y=i*430-3225
            part('pine',s*5610,y,0,1800,2100,rng.randint(2500,5200),'Sphere')
            part('pine',s*rng.randint(4510,4770),y,480,430,430,rng.randint(1100,1850),'Cone')
    for x,y in [(-2700,-1100),(-1100,1650),(1400,-1200),(2800,1550)]:
        s=1 if y<0 else -1
        part('wood',x,y+420*s,8,760,243,16)
        part('rust',x,y+420*s,281,810,295,20,rot=(s*10,0,0))
        for dx in (-352,352):part('wood',x+dx,y+512*s,134,22,22,268)
    sub=u.get_editor_subsystem(u.UnrealEditorSubsystem)
    sub.set_level_viewport_camera_info(V(-3930,20,530),u.Rotator(0,-8,0))
    u.SystemLibrary.execute_console_command(sub.get_editor_world(),'PATHS BUILD')
    if not L.save_current_level():raise RuntimeError('Save failed')
    u.log('SAWMILL SAVED '+str(len(A.get_all_level_actors())))
build()



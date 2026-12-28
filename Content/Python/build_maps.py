import unreal as u
import random
from raid import routes
V=u.Vector
A=u.get_editor_subsystem(u.EditorActorSubsystem)
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
E=u.EditorAssetLibrary
root='/Game/BloodFued/'
bp='/Game/Variant_Shooter/Blueprints/'
palette=dict(pine=(.045,.16,.08),soil=(.19,.14,.08),rust=(.45,.08,.03),wood=(.31,.17,.08),rock=(.23,.25,.26),tin=(.09,.12,.14),gold=(1,.58,.02),green=(.05,.65,.19),water=(.025,.25,.36))
mats={}
for key,rgb in palette.items():
    path=root+'MI_'+key
    if E.does_asset_exist(path): m=E.load_asset(path)
    else:
        m=u.AssetToolsHelpers.get_asset_tools().create_asset('MI_'+key,root.rstrip('/'),u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
        u.MaterialEditingLibrary.set_material_instance_parent(m,u.load_asset('/Engine/BasicShapes/BasicShapeMaterial'))
        u.MaterialEditingLibrary.set_material_instance_vector_parameter_value(m,'Color',u.LinearColor(*rgb,1))
        E.save_loaded_asset(m)
    mats[key]=m
meshes={k:u.load_asset('/Engine/BasicShapes/'+k) for k in ['Cube','Cone','Sphere']}
def spawn(cls,x,y,z,rot=None):
    return A.spawn_actor_from_class(cls,V(x,y,z),rot or u.Rotator())
def shape(key,x,y,z,w,d,h,mesh='Cube',roll=0):
    a=spawn(u.StaticMeshActor,x,y,z,u.Rotator(roll,0,0))
    c=a.get_component_by_class(u.StaticMeshComponent)
    c.set_static_mesh(meshes[mesh])
    c.set_material(0,mats[key])
    a.set_actor_scale3d(V(w/100,d/100,h/100))
    a.set_actor_label(key)
    return a
def cabin(x,y):
    shape('wood',x,y,175,790,590,350)
    for s in (-1,1):
        shape('rust',x,y+s*165,404,900,390,28,roll=s*21)
        shape('tin',x,y+s*299,113,105,10,226)
        for dx in (-240,240):shape('tin',x+dx,y+s*299,175,115,12,106)
    shape('rock',x+265,y+100,440,75,75,240)
def build(name,river):
    path=root+name
    if E.does_asset_exist(path):return
    if not L.new_level(path):raise RuntimeError(path)
    rng=random.Random(84+river)
    spawn(u.DirectionalLight,0,0,1800,u.Rotator(0,-38,32))
    spawn(u.SkyAtmosphere,0,0,0)
    spawn(u.SkyLight,0,0,1200)
    spawn(u.ExponentialHeightFog,0,0,10)
    shape('soil',0,0,-65,10000,6600,130)
    shape('water' if river else 'wood',0,0,1,9900,920 if river else 480,2)
    if river:
        for x in (-2400,100,2400):
            shape('wood',x,0,6,540,1180,12)
            for side in (-1,1):shape('wood',x+side*260,0,54,20,1060,96)
    for s in (-1,1):
        shape('rock',0,s*3250,270,10000,120,560)
        shape('rock',s*4950,0,270,120,6600,560)
        for i in range(17):
            x=i*650-5200
            shape('pine' if not river else 'rock',x,s*4430,0,2600,2600,rng.randint(2300,5600),'Sphere')
            for j in range(2):
                y=s*rng.randint(2650,3130)
                xx=x+j*280
                shape('wood',xx,y,200,47,47,400)
                for k in range(2):shape('pine',xx,y,435+k*230,420-k*80,420-k*80,640,'Cone')
    for x,y in ([(-3150,1250),(-550,-1660),(950,1820),(2950,-2150)] if river else [(-2700,-1100),(-1100,1650),(1400,-1200),(2800,1550)]):cabin(x,y)
    for x,y in routes.get(name,[]):
        shape('gold',x,y,55,105,105,110)
        for dx in (-35,35):shape('tin',x+dx,y,56,9,108,113)
        shape('wood',x+330,y,63,120,340,126)
    shape('green',-4280,0,86,430,190,98)
    shape('green',-4370,0,170,160,184,90)
    for s in (-1,1):
        for x in (-4420,-4150):shape('tin',x,s*94,42,86,38,86,'Sphere')
    spawn(u.PlayerStart,-3910,0,110)
    pickup=spawn(E.load_blueprint_class(bp+'Pickups/BP_ShooterPickup'),-3760,0,90)
    row=u.DataTableRowHandle()
    row.set_editor_property("data_table",u.load_asset(bp+"Pickups/DT_WeaponList"))
    row.set_editor_property("row_name","Rifle")
    pickup.set_editor_property("Weapon Type",row)
    if name=="LastHoller":
        for x,y in [(-3100,1700),(-1700,-1450),(-500,2400),(500,920),(2200,-850),(3850,600),(3200,-2150)]:
            spawn(E.load_blueprint_class(bp+"AI/BP_ShooterNPC"),x,y,110)
        for x,y in [(-1450,550),(1600,100),(3100,-900)]:
            spawn(E.load_blueprint_class(bp+"Pickups/BP_ShooterPickup"),x,y,90).set_editor_property("Weapon Type",row)
    else:
      for x,y in [(500,920),(2200,-850),(3850,600)]:
        spawn(E.load_blueprint_class(bp+'AI/BP_ShooterNPCSpawner'),x,y,110)
    nav=spawn(u.NavMeshBoundsVolume,0,0,150)
    nav.set_actor_scale3d(V(52,35,6))
    u.get_editor_subsystem(u.UnrealEditorSubsystem).set_level_viewport_camera_info(V(-4700,-2500,2450),u.Rotator(0,-27,26))
    if not L.save_current_level():raise RuntimeError('Save failed')
for i,name in enumerate(routes):build(name,i)
build("LastHoller",False)
L.load_level(root+'BlackBriarHollow')




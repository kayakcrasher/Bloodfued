import unreal as u
from pathlib import Path
import random
E=u.EditorAssetLibrary
A=u.get_editor_subsystem(u.EditorActorSubsystem)
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
U=u.get_editor_subsystem(u.UnrealEditorSubsystem)
root='/Game/BloodFued/Trail'
dest='/Game/BloodFued/RattlesnakeCounty_Trail'
V=u.Vector
tools=u.AssetToolsHelpers.get_asset_tools()
def run():
    if E.does_asset_exist(dest):
        L.load_level(dest)
        return
    source=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'ArtSource'/'Trail'
    trees=[]
    for name in 'WhitePineLite RidgeOakLite SugarMapleLite ClayTrack Pasture Broomsedge Shale'.split():
        folder=root+'/'+name
        if not E.does_directory_exist(folder):
            task=u.AssetImportTask()
            task.set_editor_property('filename',str(source/(name+'.glb')))
            task.set_editor_property('destination_path',folder)
            task.set_editor_property('automated',True)
            task.set_editor_property('save',True)
            tools.import_asset_tasks([task])
        matches=[a for a in map(E.load_asset,E.list_assets(folder)) if isinstance(a,u.StaticMesh)]
        if not matches:raise RuntimeError('Tree import failed '+name)
        trees.append(matches[0])
        u.log('TRAIL '+name+' '+str(matches[0].get_bounds().box_extent))
    material='/Game/BloodFued/Forest/M_Woodland'
    if E.does_asset_exist(material):m=E.load_asset(material)
    else:
        m=tools.create_asset('M_Woodland','/Game/BloodFued/Forest',u.Material,u.MaterialFactoryNew())
        m.set_editor_property('two_sided',True)
        lib=u.MaterialEditingLibrary
        colors=lib.create_material_expression(m,u.MaterialExpressionVertexColor,-360,0)
        lib.connect_material_property(colors,'',u.MaterialProperty.MP_BASE_COLOR)
        lib.recompile_material(m)
        E.save_loaded_asset(m)
    for mesh in trees:
        mesh.set_material(0,m)
        E.save_loaded_asset(mesh)
    if not E.duplicate_asset('/Game/BloodFued/RattlesnakeCounty',dest):raise RuntimeError('duplicate failed')
    E.save_asset(dest)
    if not L.load_level(dest):raise RuntimeError('load failed')
    plant(trees,m)
def plant(trees,m):
    rng=random.Random(514)
    counts=[0,0,0]
    wood=u.load_asset('/Game/BloodFued/MI_wood')
    cyl=u.load_asset('/Engine/BasicShapes/Cylinder')
    for a in A.get_all_level_actors():
        if not isinstance(a,u.StaticMeshActor):continue
        c=a.get_component_by_class(u.StaticMeshComponent)
        mesh=c.get_editor_property('static_mesh')
        if not mesh:continue
        p=a.get_actor_location()
        if mesh==cyl and abs(p.z-175)<.01:
            a.set_actor_scale3d(V(.42,.42,2.4))
            a.set_actor_location(V(p.x,p.y,120),False,True)
            a.set_actor_hidden_in_game(True)
        if mesh.get_name()!='Cone' or p.z>700:continue
        edge=p.z>600
        i=rng.choices([0,1,2],[7,2,1] if edge else [4,4,2])[0]
        counts[i]+=1
        if edge:c.set_cast_shadow(False)
        s=rng.uniform(1.12,1.67) if edge else rng.uniform(.68,1.05)
        c.set_static_mesh(trees[i])
        c.set_material(0,m)
        a.set_actor_scale3d(V(s,s,s*rng.uniform(.91,1.16)))
        a.set_actor_location(V(p.x,p.y,-5),False,True)
        a.set_actor_rotation(u.Rotator(0,rng.uniform(-2,2),rng.uniform(-180,180)),False)
        a.set_actor_enable_collision(False)
        a.set_actor_label(['White Pine','Ridge Oak','Sugar Maple'][i])
        if abs(p.z-530)>1:
            trunk=A.spawn_actor_from_class(u.StaticMeshActor,V(p.x,p.y,125))
            tc=trunk.get_component_by_class(u.StaticMeshComponent)
            tc.set_static_mesh(cyl)
            tc.set_material(0,wood)
            trunk.set_actor_scale3d(V(.44*s,.44*s,2.5))
            trunk.set_actor_hidden_in_game(True)
            trunk.set_folder_path('Trail/Trunks')
    landscape(trees,m,rng)
    U.set_level_viewport_camera_info(V(-4890,-3900,166),u.Rotator(0,-6,0))
    u.SystemLibrary.execute_console_command(U.get_editor_world(),'PATHS BUILD')
    if not L.save_current_level():raise RuntimeError('save')
    u.log('TRAIL saved '+str(counts))

def landscape(meshes,m,rng):
    import math
    road,ground,grass,rock=meshes[3:]
    def piece(mesh,x,y,z,yaw=0,sx=1,sy=1,sz=1):
        if mesh.get_bounds().box_extent.y>mesh.get_bounds().box_extent.x*1.1:
            yaw+=90
            sx,sy=sy,sx
        a=A.spawn_actor_from_class(u.StaticMeshActor,V(x,y,z),u.Rotator(0,0,yaw))
        a.set_folder_path('Trail/'+mesh.get_name())
        a.set_actor_enable_collision(False)
        a.set_actor_scale3d(V(sx,sy,sz))
        c=a.get_component_by_class(u.StaticMeshComponent)
        c.set_static_mesh(mesh)
        c.set_material(0,m)
        c.set_cast_shadow(mesh==rock)
        if mesh==grass:c.set_editor_property('ld_max_draw_distance',3100)
    piece(ground,0,0,.55)
    nr=ng=ns=0
    for a in A.get_all_level_actors():
        if not isinstance(a,u.StaticMeshActor):continue
        c=a.get_component_by_class(u.StaticMeshComponent)
        mesh=c.get_editor_property('static_mesh')
        if not mesh:continue
        p=a.get_actor_location()
        s=a.get_actor_scale3d()
        def hide():
            c.set_visibility(False)
            a.set_actor_hidden_in_game(True)
        if mesh.get_name()=='Sphere' and abs(p.z-42)<.01:
            hide()
            piece(rock,p.x,p.y,0,rng.uniform(-25,25))
            ns+=1
        if mesh.get_name()!='Cube':continue
        if abs(s.x-2.35)<.01 and abs(s.y-.13)<.01 and p.z==3:hide()
        if s.x<55 or abs(s.z-.02)>.001 or min(abs(s.y-7.5),abs(s.y-5.4))>.01:continue
        hide()
        yaw=a.get_actor_rotation().yaw
        piece(road,p.x,p.y,1.05+nr*.37,yaw,s.x/136,s.y/7.52)
        nr+=1
        t=math.radians(yaw)
        for side in (-1,1):
            for j in range(1100,int(s.x*100)-900,440):
                along=j-50*s.x+rng.uniform(-80,80)
                offset=side*(s.y*50+rng.uniform(210,370))
                x=p.x+along*math.cos(t)-offset*math.sin(t)
                y=p.y+along*math.sin(t)+offset*math.cos(t)
                if any(math.hypot(x-a0,y-b0)<radius for a0,b0,radius in [(-6800,-3900,1710),(6800,-3900,1800),(0,6300,1480),(0,0,1050)]):continue
                piece(grass,x,y,0,yaw+rng.uniform(-13,13),rng.uniform(.87,1.34),1,rng.uniform(.7,1.45))
                ng+=1
    u.log(f'TRAIL {nr} roads {ng} grass {ns} rocks')
    if nr!=6 or ns!=24:raise RuntimeError('unexpected county layout')
run()

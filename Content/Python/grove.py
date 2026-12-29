import unreal as u
from pathlib import Path
import random
E=u.EditorAssetLibrary
A=u.get_editor_subsystem(u.EditorActorSubsystem)
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
U=u.get_editor_subsystem(u.UnrealEditorSubsystem)
root='/Game/BloodFued/Forest'
dest='/Game/BloodFued/RattlesnakeCounty_Forest'
V=u.Vector
tools=u.AssetToolsHelpers.get_asset_tools()
def run():
    if E.does_asset_exist(dest):
        L.load_level(dest)
        return
    source=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))/'ArtSource'/'Forest'
    trees=[]
    for name in ['WhitePine','RidgeOak','SugarMaple']:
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
        u.log('GROVE '+name+' '+str(matches[0].get_bounds().box_extent))
    material=root+'/M_Woodland'
    if E.does_asset_exist(material):m=E.load_asset(material)
    else:
        m=tools.create_asset('M_Woodland',root,u.Material,u.MaterialFactoryNew())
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
            trunk.set_folder_path('Forest/Trunks')
    U.set_level_viewport_camera_info(V(-8230,-3880,220),u.Rotator(0,3,0))
    u.SystemLibrary.execute_console_command(U.get_editor_world(),'PATHS BUILD')
    if not L.save_current_level():raise RuntimeError('save')
    u.log('GROVE saved '+str(counts))
run()

import unreal as u
A=u.get_editor_subsystem(u.EditorActorSubsystem)
E=u.EditorAssetLibrary
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
assert w.get_name()=='RattlesnakeCounty_Trail'
folder='/Game/Variant_Shooter/Blueprints/Pickups/'
pickup=E.load_blueprint_class(folder+'BP_ShooterPickup')
items=list(u.GameplayStatics.get_all_actors_of_class(w,pickup))
classes={}
for row in ['Rifle','Pistol','GrenadeLauncher']:
    path='/Game/BloodFued/Trail/BP_TrailPickup_'+row
    bp=E.load_asset(path) if E.does_asset_exist(path) else u.BlueprintEditorLibrary.create_blueprint_asset_with_parent(path,pickup)
    weapon=E.load_blueprint_class(folder+'Weapons/BP_ShooterWeapon_'+row)
    default=u.get_default_object(bp.generated_class())
    default.modify()
    default.set_editor_property('Weapon Class',weapon)
    table=u.DataTableRowHandle()
    table.set_editor_property('data_table',E.load_asset(folder+'DT_WeaponList'))
    table.set_editor_property('row_name',row)
    default.set_editor_property('Weapon Type',table)
    u.BlueprintEditorLibrary.compile_blueprint(bp)
    assert E.save_loaded_asset(bp,False)
    classes[row]=(bp.generated_class(),weapon)
    assert u.get_default_object(bp.generated_class()).get_editor_property('Weapon Class')==weapon
    u.log('PICKUP ready '+row)
assert len(items)==12
for a in items:
    row=str(a.get_editor_property('Weapon Type').get_editor_property('row_name'))
    cls,weapon=classes[row]
    if a.get_class()!=cls:
        b=A.spawn_actor_from_class(cls,a.get_actor_location(),a.get_actor_rotation())
        b.set_folder_path(a.get_folder_path())
        assert b.get_editor_property('Weapon Class')==weapon
        assert A.destroy_actor(a)
assert L.save_current_level()
u.log('PICKUP fixed 12')

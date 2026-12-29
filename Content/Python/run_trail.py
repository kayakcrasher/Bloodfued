import unreal as u,runpy
for name in ['fix_trail','bench_trail']:
    runpy.run_path(u.Paths.convert_relative_path_to_full(u.Paths.project_content_dir())+'Python/'+name+'.py')

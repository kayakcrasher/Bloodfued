import unreal as u,runpy,importlib,county
u.unregister_slate_post_tick_callback(county.handle)
importlib.reload(county)
runpy.run_path(u.Paths.convert_relative_path_to_full(u.Paths.project_content_dir())+'Python/bench_trail.py')

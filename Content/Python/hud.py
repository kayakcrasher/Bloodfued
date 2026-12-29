"""Game HUD text and the debug-text switch.

The mission scripts used to show their HUD with print_string. Unreal draws
"'DisableAllScreenMessages' to suppress" under any on-screen debug message,
so the HUD now goes into a widget, WBP_BloodFuedHUD, instead.

Debug text is off by default. To bring it back for debugging, run in the
editor console:
    py import hud; hud.debug(True)
That shows the AI state labels ("Idling while Searching" and so on) and puts
the HUD back on print_string. hud.debug(False) hides them again. The AI part
edits the StateTree assets, so it stays until you change it back; the HUD
part is the file Saved/DebugText.flag.
"""
import os
import unreal as u

WIDGET_DIR = '/Game/BloodFued/UI'
WIDGET = WIDGET_DIR + '/WBP_BloodFuedHUD'
AI_TREES = ('/Game/Variant_Shooter/Blueprints/AI/ST_Shooter',
            '/Game/Variant_Shooter/Blueprints/AI/ST_Shooter_ShootAtTarget')
FLAG = 'DebugText.flag'

_lines = {}      # key -> [text, color, expires at (world seconds)]
_view = {}       # 'world', 'widget', 'text'


def _flag():
    return u.Paths.project_saved_dir() + FLAG


def debug_on():
    return os.path.isfile(_flag())


def show(world, text, color, duration, key):
    """Show one HUD line under `key`, replacing that key's last line."""
    if debug_on():
        u.SystemLibrary.print_string(world, text, True, False, color, duration, key)
        return
    if _view.get('world') != world.get_path_name():
        _lines.clear()
    now = u.GameplayStatics.get_time_seconds(world)
    _lines[key] = [text, color, now + duration]
    _draw(world, now)


def _draw(world, now):
    for k in [k for k, v in _lines.items() if v[2] < now]:
        del _lines[k]
    label = _label(world)
    if not label:
        return
    if not _lines:
        label.set_text('')
        return
    last = list(_lines.values())[-1]
    label.set_text('\n'.join(v[0] for v in _lines.values()))
    label.set_color_and_opacity(u.SlateColor(specified_color=last[1]))


def _label(world):
    if _view.get('world') != world.get_path_name():
        _view.clear()
        # EditorAssetLibrary refuses to load during Play, so load the class directly.
        cls = u.load_class(None, WIDGET + '.WBP_BloodFuedHUD_C')
        pc = u.GameplayStatics.get_player_controller(world, 0)
        if not cls or not pc:
            return None
        # Create Widget is hidden from Python. A plain new object works: the
        # widget initializes itself from its class when it joins the viewport.
        w = u.new_object(cls, outer=pc)
        w.set_owning_player(pc)
        w.add_to_viewport(10)
        _view.update(world=world.get_path_name(), widget=w, text=w.get_editor_property('Msg'))
    return _view.get('text')


def build_widget(rebuild=False):
    """Create WBP_BloodFuedHUD: shadowed text under the health bar, top left."""
    if u.EditorAssetLibrary.does_asset_exist(WIDGET):
        if not rebuild:
            return u.load_asset(WIDGET)
        u.EditorAssetLibrary.delete_asset(WIDGET)
    ws = u.get_editor_subsystem(u.WidgetBlueprintEditorSubsystem)
    bp = ws.create_widget_blueprint(WIDGET_DIR, 'WBP_BloodFuedHUD', u.UserWidget)
    root = ws.create_and_add_widget(bp, u.CanvasPanel, 'Root')
    info = ws.create_and_add_widget(bp, u.TextBlock, 'Msg', root.widget)
    ws.toggle_widget_as_variable(bp, info.widget, True)
    t = info.widget
    font = t.get_editor_property('font')
    font.set_editor_property('size', 20)
    t.set_editor_property('font', font)
    t.set_editor_property('shadow_offset', u.Vector2D(2, 2))
    t.set_editor_property('shadow_color_and_opacity', u.LinearColor(0, 0, 0, .85))
    slot = info.slot
    slot.set_position(u.Vector2D(48, 88))
    slot.set_auto_size(True)
    ws.compile_widget_blueprint(bp)
    u.EditorAssetLibrary.save_asset(WIDGET, only_if_is_dirty=False)
    return bp


def ai_labels(on):
    """Turn the AI's Debug Text tasks on or off in both shooter StateTrees."""
    s = u.get_editor_subsystem(u.StateTreeEditingSubsystem)
    changed = 0
    for path in AI_TREES:
        st = u.load_asset(path)
        seen = set()
        for state in s.get_states(st):
            for task in state.get_editor_property('tasks'):
                node = task.get_editor_property('node')
                if 'StateTreeDebugTextTask' not in str(node.export_text()).split('(')[0]:
                    continue
                tid = task.get_editor_property('id')
                if str(tid.export_text()) in seen:
                    continue
                seen.add(str(tid.export_text()))
                if s.is_task_enabled(st, tid) != on:
                    s.set_task_enabled(st, tid, on)
                    changed += 1
        s.compile(st)
        u.EditorAssetLibrary.save_asset(path, only_if_is_dirty=False)
    return changed


def debug(on):
    """Show (True) or hide (False) all debug text: AI labels and print_string HUD."""
    n = ai_labels(on)
    if on:
        open(_flag(), 'w').close()
    elif debug_on():
        os.remove(_flag())
    u.log(f'hud.debug({on}): {n} AI label tasks changed')
    return n

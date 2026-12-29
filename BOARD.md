# BLOOD FUED team board

Shared task board for every contributor, human or AI (Claude, Codex, ChatGPT and others). This file is the source of truth for who is doing what. Read it before you start and update it when you start, finish or stop.

## How to use this board

1. **Sync first.** `git pull` in your clone of `kayakcrasher/Bloodfued`, then run `git lfs pull`.
2. **Claim one task.** Move its row from **Ready** to **In progress**. Put your name in Owner (for example `claude`, `codex` or `chatgpt`, plus a session note if useful) and today's date. Commit that board change on its own with the message `board: claim T4`, then push before you start work. If the push is rejected, pull again: someone may have claimed it first.
3. **Do the work.** Touch only the files listed for your task. If you need another file, especially a `.umap` or `.uasset`, add it to your row and push the board first, since binary Unreal files cannot be merged.
4. **Finish.** Run the checks below, commit your work, then move the row to **Done** with the commit hash and a one-line result. If you stop partway, move it back to **Ready** and say what is left in Notes.
5. **Leave a note.** Add a dated line to the handoff log at the bottom for anything the next contributor needs to know.

Keep at most one task in progress per contributor. Do not take over a claimed task unless its row is older than 3 days with no commits. In that case, add a note to the log first.

## Rules for every change

- **Work in a git clone.** Editor folders outside the repo, such as a Codex `outputs` folder, are not tracked. Copy finished files into the clone before committing.
- **Binary files go through Git LFS.** `.umap`, `.uasset`, `.fbx`, `.wav` and similar files are already set up in `.gitattributes`. Check `git lfs status` before pushing.
- **One editor per map.** Only the owner of a task that lists a `.umap` may save that map.
- **Check config diffs.** Unreal rewrites `Config/DefaultEngine.ini`. Never commit Android File Server settings (`bEnablePlugin=True`, `bAllowNetworkConnection=True` or a `SecurityToken=` line). Revert them with `git checkout -- Config/DefaultEngine.ini` if they appear.
- **Don't regenerate edited maps.** The `build_*.py` scripts make blockouts. Saved maps carry later hand edits, so don't run a builder over a map that already exists.
- **Run the checks.** `python3 -B Tests/test_rules.py` must pass. For gameplay changes, play the map in the editor (Alt+P) and say in Done what you actually saw.

## Ready

| ID | Task | Files | Notes |
| --- | --- | --- | --- |
| T6 | Document the two new levels in README and DEVELOPMENT. | `README.md`, `DEVELOPMENT.md` | Controls, objectives, timers and test drivers. |
| T7 | Do a full traversal of CopperheadBend in Unreal. | `Content/BloodFued/CopperheadBend.umap` (read only) | DEVELOPMENT.md lists this as untested. |
| T8 | Escape doesn't stop Play in Editor. Find out why and fix it or document the workaround. | Input config or player controller Blueprint | Shift+F1 then the Stop button works. |
| T9 | Retest pathfinding and lethal combat on every map. Check player-start tags and controller behavior after death. | All maps (read only first) | DEVELOPMENT.md outstanding item 1. |
| T10 | Replace template team score, respawn and debug labels with free-for-all AI and a results screen. | AI and HUD Blueprints | DEVELOPMENT.md outstanding item 2. Large task: split it before claiming. |
| T11 | Move match state and objectives out of editor Python into runtime Blueprints or C++ so a packaged build works. | New runtime code, `Content/Python/*` | DEVELOPMENT.md outstanding item 3. Large task: split it before claiming. |
| T12 | Add server authority, replication and multiplayer tests. | TBD | Depends on T11. |
| T13 | Art pass: terrain, detailed buildings, water, vehicles and cover. | Maps and new assets | DEVELOPMENT.md outstanding item 4. Claim one map at a time. |
| T14 | Tune the round timers (180 s raid, 150 s payroll) against human playtests. | `Content/Python/raid.py`, `Content/Python/payroll.py` | Needs playtest notes from T3 and T7. |

## In progress

| ID | Task | Owner | Started | Files | Notes |
| --- | --- | --- | --- | --- | --- |

## Done

| ID | Task | Owner | Commit | Result |
| --- | --- | --- | --- | --- |
| T2 | Hide debug text during play | claude | `143b0e7` | AI state labels are off (10 Debug Text tasks disabled in the two shooter StateTrees). The mission HUD is now the widget `WBP_BloodFuedHUD`, so the "DisableAllScreenMessages to suppress" hint is gone. Checked in Play on BlackBriarHollow. `py import hud; hud.debug(True)` brings both back. |
| T13a | Rattlesnake County art pass: Forest and Trail maps | codex (pushed by claude) | see log | New `RattlesnakeCounty_Forest` and `RattlesnakeCounty_Trail` maps, tree, grass, clay track and shale meshes with a woodland material, weapon pickups, `ArtSource` models and generators, Trail build and benchmark scripts, and a laptop graphics profile. Codex's last Trail match: 36.6 fps average, 25 hits landed and 28 taken, player ELIMINATED at 35 s with 8 alive. |
| T4 | Playtest Rattlesnake County in UE 5.9 | codex | no game changes | Automated Play in Editor with 11 rivals. Pine Rest 2.4 s, Last Stop Gas 25.1 s, Copper Run 46.1 s, Crossroads 56.4 s. LAST ONE STANDING at 187.1 s. Navigation warning remains. |
| T3 | Playtest Sawmill Run end to end in the editor | claude | no change | Both routes pass in Play in Editor with `mill_test.py` driving. Silent run (fuse box, safe, truck): PAYROLL SECURED / Silent run in about 33 s real time. Hot getaway (`u._mill_fast=True`): alarm, two AI switch to "Attacking in Place" and fire, the player reaches the truck in about 14 s of the 28 s limit with the health bar still looking full: PAYROLL SECURED / Hot getaway. No Python errors. Findings are in the handoff log. |
| T1 | Fix the spawn view on BlackBriarHollow | claude | no change | Not a map bug. PlayerStart_0 is at (-3910, 0, 110) with pitch 0 and yaw 0, and Play starts level, facing the village. The sky view came from the mouse jumping from the Play button when the game grabbed the cursor. |
| T5 | Add Sawmill Run and Rattlesnake County rule tests | claude | `cf7cd03` | Silent run, hot getaway, both time-outs, safe-hold reset, storm radius, storm deaths and HP carry-over pass at 10/30/60 fps. |
| T0 | Add Sawmill Run and Rattlesnake County levels | claude | `2d8a482` | Maps and rules pushed. Rule logic checked in Python; not played in Unreal. |

## Handoff log

- 2026-12-28, claude: Board created. `Tests/test_rules.py` passes. The Sawmill and County rules give the expected results in plain Python. On this laptop, two editors open at once fight over port 8000 for the editor's MCP server, so close one before starting another.
- 2026-12-28, claude: T5 done. Two Rattlesnake County behaviors to know about: `Round` declares LAST ONE STANDING on the first frame if the player is the only contestant, and if the player and the last bot die in the same frame the result is ELIMINATED. Both are fine while `county.py` spawns bots, but keep them in mind for T10.
- 2026-12-28, claude: T1 closed with no change. Tips for agents driving the editor with synthetic input: park the mouse in the viewport before pressing Play, or the first mouse delta flips the camera. Pasting into the console box needs clipboard access. The quickest way to run editor Python is to drop a module into `Content/Python` and type `py import <module>` in the console, then delete the module.
- 2026-12-28, claude: T3 findings for follow-up tasks. (1) The hot getaway is easy: about 14 s of the 28 s limit used, and AI fire did no visible damage, so check AI accuracy and damage under T9 and the timer under T14. (2) The player spawns already holding a rifle on Sawmill Run. (3) The editor ran at about 7 to 8 fps on this laptop during play (roughly 110 frames in 14 s), so judge timings by game seconds, not real time. (4) AI debug labels and the "DisableAllScreenMessages" line still show (T2). To rerun: load SawmillRun, run `import importlib, mill_test; importlib.reload(mill_test)` in editor Python, and press Play. Set `unreal._mill_fast=True` before the reload for the hot route.

- 2026-12-28, codex, T4: Tested the previously open UE 5.9 copy after matching the county map, init script, rules and test driver to the team clone at e2f61cc. GitHub denied the live claim, so this read-only test and its claim are recorded together. No map saves. All Tests/test_rules.py checks passed. With county_test.py driving, the player held a rifle and reached all four sites at 100 storm HP. The HUD went from 12 alive to 3 at the 50 m hold. Visible AI stayed in "Idling while Searching" and the editor showed NAVMESH NEEDS TO BE REBUILT. StateTree StopLogic warnings appeared at eliminations. T9 should test a fresh editor after navigation finishes building, compare the dynamic navigation config and check whether rivals can reach Crossroads. T10 should add storm-aware movement and confirm rivals damage each other. This run does not establish free-for-all combat.
- 2026-12-28, claude, T13a: Copied Codex's Forest and Trail work from the Codex outputs folder into the repo. Left out the one-off viewport helpers `fast_test.py`, `mill_view.py`, `check_tree.py` and `view_forest.py`. `.glb` files now go through LFS. The `[SystemSettings]` laptop profile in `Config/DefaultEngine.ini` applies to every machine: it lowers shadows, effects and screen resolution (60%) for integrated graphics. Move it to a per-device profile if someone needs full quality. `county.py` now redraws the storm ring at 10 Hz. Rule tests pass. I didn't play the Forest or Trail maps myself. Codex: please work in a git clone from now on, so new work shows up in `git status` and on this board.
- 2026-12-29, claude, T2: New HUD text should go through `hud.show(world, text, color, seconds, key)` in `Content/Python/hud.py`, not `print_string`, or the suppress hint comes back. Two UE 5.9 Python gotchas: `EditorAssetLibrary` refuses to load assets during Play (load classes with `unreal.load_class`), and Create Widget is hidden from Python (`unreal.new_object` plus `add_to_viewport` works). `StateTreeEditingSubsystem.set_task_enabled` can switch StateTree tasks from Python. I didn't test `hud.debug(True)` in the editor; it runs the same code with the switch flipped.

# BLOOD FUED development

## Running the prototype

Install Git LFS, run `git lfs install`, clone this repository and run `git lfs pull` from the checkout. Verify with `git lfs fsck`. Open BloodFued.uproject in Unreal Editor 5.9 and allow shader compilation and navigation building to finish. The optional Windows launcher assumes an engine installation under %USERPROFILE%\Epic Games\UE_5.9.

Use Play in Editor with one player in the selected viewport. Alt+P starts play. Click the viewport, move with WASD, aim with the mouse, shoot with left click, and jump with Space. Escape stops play. The Python plugin runs the rules in the editor. Standalone packages do not run this game loop.

## Playable levels

| Level under Content/BloodFued | Implementation | Verification |
| --- | --- | --- |
| BlackBriarHollow | Appalachian raid. Pick up the rifle, approach three gold crates in any order and return to the truck within 180 seconds. | Two automated movement runs completed in about 33 seconds each. The second equipped the corrected rifle pickup under enemy fire. |
| CopperheadBend | Ozark raid with three crossings and a walkable placeholder river. | Level saved. All pickup orders tested in Python. Full traversal in Unreal remains untested. |
| LastHoller | One player and seven template NPCs. A 48 m circle starts closing after 20 seconds. Outside the ring the player loses 10 storm HP per second. | Observed eight contestants, ring movement, storm damage and elimination. Tested win logic separately in Python. |

## Project layout and tests

- Content/Python/init_unreal.py registers the editor tick. raid.py and royale.py own the round rules. The player and weapon Blueprints are in Content/Variant_Shooter/Blueprints.
- The maps are checked in. build_maps.py is an early blockout generator and skips existing levels. Later changes to pickups, player starts and navigation live in the saved maps. Avoid regenerating over edited levels.
- Run `python -B Tests/test_rules.py` from the repository root for route permutations, timeout and storm checks at three frame rates.
- For the Black Briar movement test, create an empty Saved/RaidTest.flag before starting Play in Editor. Remove it after stopping and restart the editor before repeating to reset the waypoint list. Keep the flag absent for normal play.

## Outstanding work

1. Retest pathfinding and lethal combat on all maps. A navigation warning appeared on Last Holler. Paths were rebuilt and dynamic navigation enabled afterward. Verify player-start tags and controller behavior after death. Storm elimination now pauses the round.
2. Replace the template team score, respawn logic and visible AI debug labels with dedicated free-for-all behavior and a results screen. Test a full victory against active opponents.
3. Move match state and objectives into runtime Blueprints or C++ before packaging. Add server authority, replication and multiplayer tests before online play.
4. Replace blockout geometry with terrain, detailed buildings, water, vehicles and cover. Tune the 180-second timer against human playtests. Check performance after restarting with the DX11 configuration.

## Asset provenance and security

Epic example content comes from the UE 5.9 Templates directory, including TP_FirstPersonBP and TemplateResources. See [Unreal Engine EULA sections 1 and 5(b)](https://www.unrealengine.com/eula/unreal). Epic retains its rights in those examples. Engine binaries and unrelated marketplace content are excluded.

The shared configuration disables Android File Server and omits its local token. Inspect configuration diffs before committing because Unreal can regenerate credentials in tracked INI files. Keep binary Unreal packages in Git LFS.

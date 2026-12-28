# Instructions for AI contributors

BLOOD FUED is an Unreal Engine 5.9 prototype. The round rules are editor Python in `Content/Python`, and the maps are in `Content/BloodFued`.

Before doing anything:

1. Read [BOARD.md](BOARD.md). It lists open tasks, who owns them and the rules for every change.
2. Claim a task on the board and push that claim before you edit anything else.
3. Read [DEVELOPMENT.md](DEVELOPMENT.md) for setup, controls and tests.

Short version of the rules:

- Edit only the files your claimed task lists. Binary Unreal files cannot be merged.
- Keep binary assets in Git LFS.
- Never commit Android File Server settings or a `SecurityToken` from `Config/DefaultEngine.ini`.
- `python3 -B Tests/test_rules.py` must pass before you commit.
- When you finish, move your task to Done with the commit hash and add a line to the handoff log.

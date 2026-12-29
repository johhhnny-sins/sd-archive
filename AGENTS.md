# Instructions for AI coding agents

This repo copies memory cards to two drives, verifies every photo, video and sound file with MD5 and sorts them by camera. The cards hold the only copy of someone's work. You are working on real photos.

## Requirements

- Windows 10 or 11
- Python 3.11 or newer (`py ingest.py ...`), with no packages to install. Or `ingest.exe` from the [release ZIP](https://github.com/johhhnny-sins/sd-archive/releases/latest), which takes the same commands.
- Memory cards in a reader, and ideally two different physical drives

Do not run `ingest.py` without a command: it opens a window.

## Workflow

1. `py ingest.py list --json`. Tell the user which cards and cameras were found and how much is on them.
2. Ask for the event name, the date (or the whole card), the main folder and the second folder. The two must be on different physical drives; two partitions of one drive are not a backup.
3. If a camera is not recognised, ask which place it gets: `CAM1`, `CAM2`, `RECORDER` or `DRONE`. Do not guess.
4. Dry run. It writes nothing:
   `py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run`
   Use `--all` instead of `--card` when every camera is recognised.
5. Show the plan, all warnings (camera clocks, files from other days, free space) and what would not be copied.
6. After the user confirms, run the same command with `--yes` instead of `--dry-run`. Large cards take a long time: do not stop it because it is quiet.
7. Report the result of each card. Exit codes: `0` green, `1` red, `2` yellow, `3` nothing was done.

Check an event again later: `py ingest.py verify "D:\Weddings\Ana & Mihai"`

## Rules

- Never write to, delete from, rename on, move from or format a memory card, with this tool or any other command.
- Say that a card is safe to format only if its result is green. The user formats it, in the camera.
- Yellow or red: explain the notes and stop. Do not work around them.
- Never copy before the user confirms the dry run. Never add `--yes` on your own.
- Do not delete, move or overwrite files in the event folders. Do not edit `_checksums.md5`.
- If the copy stops, run the same command again. It continues from where it was.
- Do not post client photos, file lists or `%APPDATA%\SDArchive\settings.json`, which contains camera serial numbers.

## Editing this repo

- `ingest.py` is the engine and the command line, `window.py` is the window. Standard library only: do not add packages.
- Anything that touches a card must stay read-only.
- Texts exist in English and Romanian in both files. The README exists in 9 languages. Change all of them together.
- Tests: `py -B tests\test_ingest.py`. `build.ps1` runs them and builds the ZIP.
- `images/demo.gif` is a 10 to 15 second recording of real output. Record it again when the output changes.
- “More free tools” lists the author’s other public tools. When a new one is published, add it here, in all 9 languages.

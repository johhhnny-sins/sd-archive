# SD Archive for Photo and Video Shoots

**English** · [Română](README.ro.md)

The quick way to unload your SD cards after any photo or video shoot: events, corporate, weddings, christenings, studio. Free, runs on your own PC and uploads nothing.

✅ **Unloads your cards**, all at once or one by one<br>
✅ **Makes a second copy** on another drive at the same time<br>
✅ **Checks every file** with MD5, on both drives<br>
✅ **Organises the folders** by event and camera: photos, video, sound, drone<br>
✅ **Tells you which card is safe to format**. It never deletes anything from a card<br>
✅ **Window or command line (CLI)**: the same engine, with `--json` for scripts

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/Buy_me_a_coffee-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Buy me a coffee" height="46"></a>
</p>

> [!NOTE]
> **Early version (0.1).** For your first events, check the copies yourself before you format a card.

![The window after three cards](images/window.png)

## Part of a workflow

| Step | Tool |
|---|---|
| **1. Unload, back up, organise** | **SD Archive** (this one) |
| **2. Edit about 50 photos** | You, in Lightroom Classic |
| **3. Exposure and white balance on the rest** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), also free |

When the copy is done, SD Archive gives you the commands for step 3 with the right folder filled in.

## Use

1. Insert the cards, all at once or one by one.
2. Write the event name and the date, then choose two folders on **different drives**.
3. Check the folder chosen for each card: `CAM1`, `CAM2`, `RECORDER` or `DRONE`. It remembers your cameras by serial number.
4. Press **Copy and verify**.

From the ZIP: extract all of it, then open `SDArchive.exe`. It is not signed, so Windows may show a warning.

| Result | Meaning |
|---|---|
| **Green** | Every photo, video and sound file is verified in both places. You can format the card. |
| **Yellow** | The copies are good, but something was left on the card, or there is no second drive. It tells you what. |
| **Red** | Something went wrong. Do not format. |

If it stops halfway, start it again: it continues from where it was.

## Folders

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

With `--lang ro`, or RO in the window, the folder names are in Romanian.

## Command line, nothing to install

You only need [Python](https://www.python.org/downloads/) 3.11 or newer. There are no packages to install. The Windows ZIP also contains `ingest.exe`, which takes the same commands without Python: `.\ingest.exe list`.

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # opens the window
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run` shows the plan and writes nothing. `--yes` does not ask. `--json` is for scripts.
- `--date` takes that day until 06:00 the next morning. Without it, the whole card is copied.
- `verify` checks an event again, months later, from the list `_checksums.md5`.
- Exit codes: `0` green, `1` red, `2` yellow, `3` nothing was done.

## What keeps your photos safe

- It never writes to a card, never deletes from it and never formats it.
- It never overwrites a file. If another file has the same name, the new one gets its own folder or the card turns red.
- After writing, it reads both copies back **from the drive**, not from Windows memory, and compares their MD5 with the card.
- It warns you when a camera clock looks wrong by hours or days. It cannot detect a difference of a few minutes.
- Small files the camera makes for itself (`.DAT`, `.THM`, `.LRV`, `.BIM` and similar) are counted, but not copied.

## What has been tested

| | |
|---|---|
| Copy, check, stop, continue | Automatic tests, plus 120 real NEF files and 3 videos from a Nikon Z6 II and a D750, compared with a separate MD5 tool |
| Real memory cards in a reader | Tested by the author |
| Canon, Sony, Fujifilm, DJI | **Not tested yet.** Cameras are not recognised from CR3 files or from cards with only video: choose the folder yourself |
| Mac and Linux | **Not tested** |

## Alternatives

[Ingesto](https://github.com/noar-justedit/ingesto) and [Stow](https://www.lumirastudio.com/stow/) are free and made for video crews. Choose them if you need MHL lists or PDF reports. This one is made for photographers and small teams who want a simple window and ready-made folders.

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues).

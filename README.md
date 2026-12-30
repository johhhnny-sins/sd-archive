# SD Archive: SD Card Backup and Verification for Photo and Video Shoots

![A hand holding an SD card in front of the title SD Archive](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

SD Archive is a free Windows tool for photographers and video crews. It copies your SD cards to two drives at once, checks every photo, video and sound file with MD5, and tells you which card is safe to format. It runs on your own PC, uploads nothing and **never deletes anything from a card**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Always verified**: both copies are read back from the drive and compared with MD5
- **Free, also for paid shoots**: two copies at once, without a license to buy
- **Made for events**: it can take only the event day, until 06:00, and warns you when a camera clock looks wrong

> [!NOTE]
> **Early version (0.1).** For your first events, check the copies yourself before you format a card.

✅ **Unloads your cards**, all at once or one by one<br>
✅ **Makes a second copy** on another drive at the same time<br>
✅ **Checks both copies** with MD5, read back from the drive<br>
✅ **Organises the folders** by event and camera: photos, video, sound, drone<br>
✅ **Shows a clear result** for each card: green, yellow or red<br>
✅ **Window or command line (CLI)**: the same engine, with `--json` for scripts

![The window after three cards](images/window.png)

![Demo: SD Archive](images/demo.gif)

## What has been tested

| What | Status |
|---|---|
| Copy, check, stop, continue | Automatic tests, plus 120 real NEF files and 3 videos from a Nikon Z6 II and a D750, compared with a separate MD5 tool |
| Real memory cards in a reader | Tested by the author |
| Canon, Sony, Fujifilm, DJI | **Not tested yet.** Cameras are not recognised from CR3 files or from cards with only video: choose the folder yourself |
| Mac and Linux | **Not tested** |

## Prerequisites and dependencies

| What | Needed? | Details |
|---|---|---|
| Windows 10 or 11, 64-bit | Yes | Tested on Windows 11 |
| Card reader | Yes | The card must appear in Windows as a drive, or as a folder you can add |
| Two different drives with enough free space | Recommended | With only one copy, the result stays yellow |
| Internet connection | Only to download | Nothing is uploaded |
| [Python](https://www.python.org/downloads/) 3.11 or newer | Only to run the code | The ZIP does not need it. There are no Python packages to install. |
| PyInstaller | Only to build the `.exe` | `build.ps1` installs it |

## Quick start

![Four steps: insert the cards, choose two drives, copy, format when green](images/steps.png)

1. Extract the whole ZIP, then open `SDArchive.exe`. It is not signed, so Windows may show a warning.
2. Insert the cards. Write the event name and the date, then choose two folders on **different drives**.
3. Check the folder chosen for each card: `CAM1`, `CAM2`, `RECORDER` or `DRONE`. It remembers your cameras by serial number.
4. Press **Copy and verify**.

| Result | Meaning |
|---|---|
| **Green** | Every photo, video and sound file is verified in both places. You can format the card. |
| **Yellow** | The copies are good, but something was left on the card, or there is no second copy on another drive. It tells you what. |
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

## What keeps your photos safe

- It never writes to a card, never deletes from it and never formats it.
- It never overwrites a file. If another file has the same name, the new one gets its own folder or the card turns red.
- After writing, it reads both copies back **from the drive**, not from Windows memory, and compares their MD5 with the card. If a drive does not allow this, it tells you.
- It warns you when a camera clock looks wrong by hours or days. It cannot detect a difference of a few minutes.
- Small files the camera makes for itself (`.DAT`, `.THM`, `.LRV`, `.BIM` and similar) are counted, but not copied.

## Command line

With [Python](https://www.python.org/downloads/) 3.11 or newer there is nothing else to install. The Windows ZIP also contains `ingest.exe`, which takes the same commands without Python: `.\ingest.exe list`.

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

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to copy cards safely. Codex reads it automatically, and Claude Code loads it through `CLAUDE.md`. In any other tool, ask it to read `AGENTS.md` first.

Start your tool in the `sd-archive` folder, then paste:

> Read AGENTS.md. My memory cards are in the reader. Show me what is on them, run a dry run for the event “Ana & Mihai” to D: and E:, and ask me before you copy.

## Part of a workflow

| Step | Tool |
|---|---|
| **1. Unload, back up, organise** | **SD Archive** (this one) |
| **2. Edit about 50 photos** | You, in Lightroom Classic |
| **3. Exposure and white balance on the rest** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), also free |

When the copy is done, SD Archive gives you the commands for step 3 with the right folder filled in.

## How it compares

| Tool | Price | Download for Windows |
|---|---|---|
| **SD Archive** | **Free** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | Free | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

Checked on 30 December 2026. SD Archive and Ingesto always read the copies back and compare them. OffShoot compares file sizes by default; full verification is a setting. Ingesto and OffShoot are made for video crews and can also write MHL reports.

## Alternatives

[Ingesto](https://github.com/noar-justedit/ingesto) and [Stow](https://www.lumirastudio.com/stow/) are free and made for video crews. Choose them if you need MHL lists or PDF reports. SD Archive is made for photographers and small teams who want a simple window and ready-made folders.

## FAQ

**Does it delete or format my cards?** No. It only reads them. You format the card yourself, in the camera, after you see green.

**Does it upload my photos?** No. Everything stays on your PC and your drives.

**Can I use it with only one drive?** Yes, but the result stays yellow, because one copy is not a backup.

**My camera is not recognised. What do I do?** Select the card and choose its folder, for example `CAM1`. The copy and the check work the same way.

**My card does not appear in the list.** Check that Windows shows it as a drive, or press **Add folder...** and choose it.

**Windows says it protected my PC.** The program is not signed. You can read the code here first, then choose **More info → Run anyway**, or run `py ingest.py`.

## More free tools

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Open an [issue](../../issues) with your camera model, the file types on the card, your Windows version and the result you got. Please do not post clients’ photos or `settings.json`, which contains your cameras’ serial numbers.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues). Independent project, not affiliated with the camera or software brands named here.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/map-memory-card-technology-1189403/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).

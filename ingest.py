"""SD Archive: copies memory cards to two places, verifies every file, sorts it by camera.

Needs only Python 3.11 or newer. It never writes to a card, never deletes from it and never overwrites a file.
"""
import argparse, contextlib, ctypes, datetime as dt, errno, hashlib, json, locale, mmap, os, re, shutil, struct, sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

VERSION = "0.1.0"
WIN = os.name == "nt"
PHOTO = {".nef", ".nrw", ".cr2", ".cr3", ".arw", ".dng", ".raf", ".orf", ".rw2", ".pef", ".jpg", ".jpeg", ".heic", ".hif", ".heif"}
VIDEO = {".mp4", ".mov", ".mts", ".m2ts", ".avi", ".mxf", ".crm", ".braw", ".insv", ".360", ".nev", ".r3d"}
AUDIO = {".wav", ".mp3", ".m4a", ".aac", ".flac"}
# Files the camera makes for itself. They are counted and reported, but not copied.
INDEX = {".dat", ".bim", ".bin", ".ctg", ".ind", ".thm", ".lrv", ".cpi", ".bdm", ".mpl", ".inp", ".int", ".bnp", ".tdt", ".tid", ".db"}
SYSTEM = {"system volume information", "$recycle.bin", ".trashes", ".spotlight-v100", ".fseventsd", ".temporaryitems", "lost.dir"}
PREFIX = {"dcim", "private", "m4root", "clip", "avchd", "bdmv", "stream"}      # dropped from the folder path
ROLE = re.compile(r"CAM[1-9]\d?|RECORDER|DRONE")
CHUNK = 8 << 20
MANIFEST = "_checksums.md5"
LAYOUT = {
    "en": {"photo": "PHOTO_RAW", "video": "VIDEO", "drone": "DRONE", "more": ["PHOTO_DNG", "FINAL/BESTOF", "FINAL/EDITED", "FINAL/REELS", "ALBUM"]},
    "ro": {"photo": "FOTO_RAW", "video": "VIDEO", "drone": "DRONA", "more": ["FOTO_DNG", "FINAL/BESTOF", "FINAL/EDITED", "FINAL/REELS", "ALBUM"]},
}
TEXT = {
    "en": dict(
        green="SAFE TO FORMAT: every photo, video and sound file is verified in both places",
        yellow="DO NOT FORMAT YET: the copied files are good, but read the notes", red="DO NOT FORMAT: something went wrong",
        one_copy="only one copy was made", other_day="{n} files from other days were not copied", unknown="{n} files of unknown type were not copied",
        unread="{n} folders on the card could not be read", stopped="stopped, {n} files were not copied", cached="the drive does not allow direct reading, so the check may have used Windows memory",
        nothing="nothing to copy from this card", bad_name="the event name is empty or has characters that are not allowed", no_dest="choose where to copy",
        same_dest="the two destinations are the same folder", dest_on_card="a destination is on a memory card: {p}", missing="this folder or drive does not exist: {p}",
        space="not enough free space on {p}: {need} needed, {free} free", same_disk="both copies are on the same drive; if it fails, you lose both",
        clock_none="{c}: no files on that day, but there are files from {a} to {b}. Wrong date, or wrong camera clock?",
        clock_apart="{a} and {b} were never shooting at the same time ({ra} / {rb}). Check the camera clocks.",
        clock_future="{c}: the last file is from the future ({t}). Check the camera clock.",
        two_bodies="{c}: photos from more than one camera on this card: {m}", no_serial="{c}: the camera does not store a serial number, so two of the same model look the same",
        no_id="{c}: camera not recognised, check the folder chosen for it", differs="{f}: a different file with the same name already exists", mismatch="{f}: the copy does not match the card",
        bad_role="use CAM1, CAM2 ..., RECORDER or DRONE: {r}"),
    "ro": dict(
        green="POȚI FORMATA: toate pozele, filmările și sunetele sunt verificate în ambele locuri",
        yellow="NU FORMATA ÎNCĂ: ce s-a copiat e bun, dar citește observațiile", red="NU FORMATA: ceva nu a mers",
        one_copy="s-a făcut o singură copie", other_day="{n} fișiere din alte zile nu au fost copiate", unknown="{n} fișiere de tip necunoscut nu au fost copiate",
        unread="{n} foldere de pe card nu au putut fi citite", stopped="oprit, {n} fișiere nu au fost copiate", cached="discul nu permite citirea directă, deci verificarea poate să fi folosit memoria Windows",
        nothing="nimic de copiat de pe acest card", bad_name="numele evenimentului e gol sau are caractere interzise", no_dest="alege unde se copiază",
        same_dest="cele două destinații sunt același folder", dest_on_card="o destinație e pe un card de memorie: {p}", missing="folderul sau discul nu există: {p}",
        space="nu e loc destul pe {p}: trebuie {need}, liber {free}", same_disk="ambele copii sunt pe același disc; dacă se strică, le pierzi pe amândouă",
        clock_none="{c}: niciun fișier din ziua aleasă, dar există fișiere din {a} până în {b}. Dată greșită sau ceas greșit în aparat?",
        clock_apart="{a} și {b} nu au filmat sau fotografiat niciodată în același timp ({ra} / {rb}). Verifică ceasurile aparatelor.",
        clock_future="{c}: ultimul fișier e din viitor ({t}). Verifică ceasul aparatului.",
        two_bodies="{c}: poze din mai multe aparate pe același card: {m}", no_serial="{c}: aparatul nu scrie seria, deci două aparate de același model arată la fel",
        no_id="{c}: aparat nerecunoscut, verifică folderul ales pentru el", differs="{f}: există deja alt fișier cu același nume", mismatch="{f}: copia nu e identică cu cea de pe card",
        bad_role="folosește CAM1, CAM2 ..., RECORDER sau DRONE: {r}"),
}


class Problem(Exception):
    """Something the user has to fix before copying."""


class Stopped(Exception):
    """The user pressed Stop."""


@dataclass
class Item:
    path: str
    sub: str        # folder path on the card, without DCIM and the like
    kind: str       # photo, video, audio
    size: int
    mtime: float
    time: float     # when it was taken: EXIF for photos, otherwise the file time


@dataclass
class Card:
    root: str
    label: str
    key: tuple
    items: list = field(default_factory=list)
    unknown: list = field(default_factory=list)
    index: int = 0
    unread: list = field(default_factory=list)
    cameras: list = field(default_factory=list)     # [(model, serial)]

    @property
    def camera_id(self):
        if len(self.cameras) != 1:
            return ""
        model, serial = self.cameras[0]
        return f"{model} #{serial}" if serial else model


@dataclass
class Job:
    card: Card
    role: str
    files: list          # [(Item, path inside the event folder)]
    left: list           # files from other days
    warnings: list = field(default_factory=list)


@dataclass
class Plan:
    roots: list
    jobs: list
    warnings: list
    lang: str
    same_disk: bool = False

    @property
    def bytes(self):
        return sum(i.size for j in self.jobs for i, _ in j.files)


# ---------- camera details ----------

def _ifd(b, base, off, e, want):
    """Entries of one TIFF directory: {tag: (type, count, position of the value)}."""
    out = {}
    if base + off + 2 > len(b):
        return out
    for i in range(min(struct.unpack_from(e + "H", b, base + off)[0], 500)):
        p = base + off + 2 + 12 * i
        if p + 12 > len(b):
            break
        tag, typ, count = struct.unpack_from(e + "HHI", b, p)
        if tag in want:
            size = count * {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 7: 1}.get(typ, 1)
            out[tag] = typ, count, p + 8 if size <= 4 else base + struct.unpack_from(e + "I", b, p + 8)[0]
    return out


def photo_info(path, head=1 << 17):
    """(model, serial, time) from TIFF-based RAW files and JPEG; None for other formats such as CR3."""
    try:
        with open(path, "rb") as f:
            b = f.read(head)
        base = 0
        if b[:2] == b"\xff\xd8":
            base = b.find(b"Exif\0\0", 0, 1 << 16) + 6
            if base < 6:
                return None
        e = {b"II": "<", b"MM": ">"}.get(b[base:base + 2])
        if not e:
            return None
        text = lambda t: b[t[2]:t[2] + t[1]].split(b"\0")[0].decode("ascii", "replace").strip()
        number = lambda t: struct.unpack_from(e + "I", b, t[2])[0]
        top = _ifd(b, base, struct.unpack_from(e + "I", b, base + 4)[0], e, {0x110, 0x8769})
        if 0x110 not in top:
            return None
        model, serial, when = text(top[0x110]), "", None
        if 0x8769 in top:
            exif = _ifd(b, base, number(top[0x8769]), e, {0xA431, 0x927C, 0x9003})
            if 0x9003 in exif:
                with contextlib.suppress(ValueError, OverflowError, OSError):
                    when = dt.datetime.strptime(text(exif[0x9003]), "%Y:%m:%d %H:%M:%S").timestamp()
            if 0xA431 in exif:
                serial = text(exif[0xA431])
            elif 0x927C in exif and b[exif[0x927C][2]:][:6] == b"Nikon\0":       # older Nikons keep it here
                m = exif[0x927C][2] + 10
                me = {b"II": "<", b"MM": ">"}.get(b[m:m + 2])
                note = _ifd(b, m, struct.unpack_from(me + "I", b, m + 4)[0], me, {0x1D}) if me else {}
                if 0x1D in note:
                    serial = text(note[0x1D])
        return (model, serial, when) if model else None
    except (OSError, struct.error):
        return None


# ---------- cards ----------

def find_cards(not_on=()):
    """Folders where a memory card is mounted. Drives that hold one of the not_on folders are skipped."""
    if WIN:
        k = ctypes.windll.kernel32
        k.SetErrorMode(1)       # no "insert a disk" window for empty readers
        bits = k.GetLogicalDrives()
        drives = [(f"{chr(65 + i)}:\\", k.GetDriveTypeW(f"{chr(65 + i)}:\\")) for i in range(26) if bits >> i & 1]
    else:
        user = os.environ.get("USER", "")
        drives = [(e.path, 2) for d in ("/Volumes", f"/media/{user}", f"/run/media/{user}") if os.path.isdir(d) for e in os.scandir(d)]
    found = []
    skip = {(os.path.splitdrive(os.path.abspath(p))[0].upper() + "\\") for p in (os.environ.get("SystemDrive", "C:") + "\\", *not_on) if p} if WIN else set()
    for root, kind in drives:
        if root in skip or kind not in (2, 3):
            continue
        try:
            names = {n.lower() for n in os.listdir(root)}
        except OSError:
            continue
        # USB readers sometimes show up as fixed drives, so a DCIM folder is enough. "Private" alone can be anyone's folder
        if "dcim" in names or kind == 2 and ("private" in names or _has_audio(root)):
            found.append(root)
    return found


def _has_audio(root):
    for depth, (_, dirs, names) in enumerate(os.walk(root)):
        dirs[:] = [d for d in dirs if d.lower() not in SYSTEM]
        if any(os.path.splitext(n)[1].lower() in AUDIO for n in names):
            return True
        if depth > 50:
            return False
    return False


def _label(root):
    name = os.path.basename(os.path.normpath(root))
    if WIN and os.path.splitdrive(root)[1] in ("\\", ""):
        buf = ctypes.create_unicode_buffer(261)
        ctypes.windll.kernel32.GetVolumeInformationW(root, buf, 261, None, None, None, None, 0)
        name = buf.value
    return f"{name} ({root})" if name else root


def card_key(root):
    """Which card, with what on it: a card that comes back with new photos must be read again and lose its old verdict."""
    used = shutil.disk_usage(root).used if os.path.ismount(root) else 0      # a plain folder shares its drive with other files
    return os.path.normcase(os.path.abspath(root)), os.stat(root).st_dev, used


def scan(root):
    card = Card(root, _label(root), card_key(root))
    for d, dirs, names in os.walk(root, onerror=lambda e: card.unread.append(e.filename)):
        dirs[:] = sorted(x for x in dirs if x.lower() not in SYSTEM)
        parts = [] if d == root else os.path.relpath(d, root).split(os.sep)
        while parts and parts[0].lower() in PREFIX:
            parts.pop(0)
        for n in sorted(names):
            p, ext = os.path.join(d, n), os.path.splitext(n)[1].lower()
            kind = "photo" if ext in PHOTO else "video" if ext in VIDEO or ext == ".xml" else "audio" if ext in AUDIO else ""
            if ext in INDEX or n.startswith(".") or "thmbnl" in d.lower() or n.upper() in ("MEDIAPRO.XML", "CUEUP.XML"):
                card.index += 1
                continue
            try:
                st = os.stat(p)
            except OSError:
                card.unread.append(p)
                continue
            if not kind:
                card.unknown.append(p)
                continue
            # Windows can show the file time one hour off (FAT cards and daylight saving), so photos use EXIF, as Lightroom does
            info = photo_info(p) if kind == "photo" else None
            card.items.append(Item(p, os.path.join(*parts) if parts else "", kind, st.st_size, st.st_mtime, info and info[2] or st.st_mtime))
            if info and info[:2] not in card.cameras:
                card.cameras.append(info[:2])
    return card


def suggest_roles(cards, known):
    """{card key: CAM1 ...}. A known camera keeps its place; a new one gets the next free number."""
    out, by_id = {}, {}
    used = set(known.values())
    for c in cards:
        cid = c.camera_id
        role = known.get(cid) or by_id.get(cid) if cid else None
        if not role:
            model = c.cameras[0][0] if c.cameras else ""
            if c.items and all(i.kind == "audio" for i in c.items):
                role = "RECORDER"
            elif re.match(r"FC\d{3,}|DJI", model) or any(re.search(r"(^|[\\/])(\d{3}MEDIA|DJI_)", i.sub) for i in c.items[:1]):
                role = "DRONE"
            else:
                role = next(f"CAM{n}" for n in range(1, 100) if f"CAM{n}" not in used)
                used.add(role)
        if cid:
            by_id[cid] = role
        out[c.key] = role
    return out


# ---------- plan ----------

def size_text(n):
    return f"{n / 1e9:.1f} GB" if n >= 1e8 else f"{n / 1e6:.1f} MB"


def _when(t):
    return dt.datetime.fromtimestamp(t).strftime("%d.%m.%Y %H:%M")


def _in_day(t, day):
    """The day of the event plus the night, until 06:00."""
    start = dt.datetime.combine(day, dt.time(6))
    return start <= dt.datetime.fromtimestamp(t) < start + dt.timedelta(days=1)


def _same(path, item):
    st = os.stat(path)
    apart = abs(st.st_mtime - item.mtime)       # FAT keeps time in 2-second steps and can move by an hour with daylight saving
    return st.st_size == item.size and (apart <= 2 or abs(apart - 3600) <= 2)      # only a first look: MD5 decides


def make_plan(cards, roles, event, day, dests, lang="en"):
    """Checks everything and decides where each file goes. Writes nothing."""
    t, lay = TEXT[lang], LAYOUT[lang]
    event = event.strip().rstrip(".")
    if not event or re.search(r'[<>:"/\\|?*\x00-\x1f]', event):
        raise Problem(t["bad_name"])
    dests = [os.path.abspath(d) for d in dests if d]
    if not dests:
        raise Problem(t["no_dest"])
    if len({os.path.normcase(os.path.realpath(d)) for d in dests}) != len(dests):
        raise Problem(t["same_dest"])
    for d in dests:
        if not os.path.isdir(d):
            raise Problem(t["missing"].format(p=d))
        for c in cards:
            root = os.path.normcase(os.path.realpath(c.root))
            if os.path.normcase(os.path.realpath(d)).startswith(root.rstrip("\\/") + os.sep) or os.path.normcase(os.path.realpath(d)) == root:
                raise Problem(t["dest_on_card"].format(p=d))
    roots = [os.path.join(d, event) for d in dests]
    warnings, jobs, planned = [], [], {}
    same_disk = len(dests) > 1 and len({os.stat(d).st_dev for d in dests}) == 1
    if same_disk:
        warnings.append(t["same_disk"])
    for c in cards:
        role = roles[c.key]
        if not ROLE.fullmatch(role):
            raise Problem(t["bad_role"].format(r=role))
        take = [i for i in c.items if day is None or _in_day(i.time, day)]
        job = Job(c, role, [], [i.path for i in c.items if not (day is None or _in_day(i.time, day))])

        def target(item, n):
            top = lay["drone"] if role == "DRONE" else os.path.join(lay["photo"], role) if item.kind == "photo" else \
                os.path.join(lay["video"], "RECORDER" if item.kind == "audio" else role)
            tail = (item.sub + f"_card{n}" if item.sub else f"card{n}") if n > 1 else item.sub
            return os.path.normpath(os.path.join(top, tail, os.path.basename(item.path)))

        def clash(item, rel):
            other = planned.get(os.path.normcase(rel))
            return other is not None or any(os.path.exists(p := os.path.join(r, rel)) and not _same(p, item) for r in roots)

        # Two cards can hold different files with the same name (Sony restarts at C0001): the second one gets its own folder
        n = next(n for n in range(1, 1000) if not any(clash(i, target(i, n)) for i in take))
        for i in take:
            rel = target(i, n)
            if os.path.normcase(rel) in planned:
                raise Problem(t["differs"].format(f=i.path))
            planned[os.path.normcase(rel)] = i
            job.files.append((i, rel))
        w = job.warnings
        if len(c.cameras) > 1:
            w.append(t["two_bodies"].format(c=c.label, m=", ".join(m for m, _ in c.cameras)))
        elif c.cameras and not c.cameras[0][1]:
            w.append(t["no_serial"].format(c=c.label))
        elif not c.cameras and role not in ("RECORDER",):
            w.append(t["no_id"].format(c=c.label))
        if c.items and not take:
            times = [i.time for i in c.items]
            w.append(t["clock_none"].format(c=c.label, a=_when(min(times)), b=_when(max(times))))
        if take and max(i.time for i in take) > dt.datetime.now().timestamp() + 3600:
            w.append(t["clock_future"].format(c=c.label, t=_when(max(i.time for i in take))))
        jobs.append(job)
    spans = {}
    for j in jobs:
        if j.files and j.role.startswith("CAM"):
            times = [i.time for i, _ in j.files] + list(spans.get(j.role, ()))
            spans[j.role] = min(times), max(times)
    for a in spans:
        for b in spans:
            if a < b and (spans[a][1] < spans[b][0] or spans[b][1] < spans[a][0]):
                warnings.append(t["clock_apart"].format(a=a, b=b, ra=" - ".join(map(_when, spans[a])), rb=" - ".join(map(_when, spans[b]))))
    need, sample = {}, {}
    for r, d in zip(roots, dests):
        dev = os.stat(d).st_dev
        sample[dev] = d
        need[dev] = need.get(dev, 0) + sum(i.size for j in jobs for i, rel in j.files if not os.path.exists(os.path.join(r, rel)))
    for dev, n in need.items():
        free = shutil.disk_usage(sample[dev]).free
        if n and n + (200 << 20) > free:
            raise Problem(t["space"].format(p=sample[dev], need=size_text(n), free=size_text(free)))
    return Plan(roots, jobs, warnings, lang, same_disk)


# ---------- copy and check ----------

def disk_md5(path):
    """(MD5, read directly from the drive?). Reading normally right after writing could return the copy still in memory."""
    h = hashlib.md5()
    if WIN:
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.CreateFileW.restype = ctypes.c_void_p
        k.CreateFileW.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p]
        k.ReadFile.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
        k.CloseHandle.argtypes = [ctypes.c_void_p]
        full = os.path.abspath(path)
        full = full if full.startswith("\\\\") else "\\\\?\\" + full
        handle = k.CreateFileW(full, 0x80000000, 1, None, 3, 0x20000000 | 0x08000000, None)     # read, OPEN_EXISTING, NO_BUFFERING | SEQUENTIAL
        if handle != ctypes.c_void_p(-1).value:
            buf = mmap.mmap(-1, CHUNK)              # page-aligned, as direct reading requires
            view = (ctypes.c_char * CHUNK).from_buffer(buf)
            got = ctypes.c_uint32()
            try:
                while True:
                    if not k.ReadFile(handle, view, CHUNK, ctypes.byref(got), None):
                        raise ctypes.WinError(ctypes.get_last_error())
                    if not got.value:
                        return h.hexdigest(), True
                    h.update(memoryview(buf)[:got.value])
            finally:
                k.CloseHandle(handle)
        elif ctypes.get_last_error() != 87:         # 87: this drive does not support direct reading
            raise ctypes.WinError(ctypes.get_last_error())
    direct = False
    with open(path, "rb") as f:
        if sys.platform == "darwin":
            import fcntl
            fcntl.fcntl(f, 48, 1)                   # F_NOCACHE
            direct = True
        elif hasattr(os, "posix_fadvise"):
            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
            direct = True
        while b := f.read(CHUNK):
            h.update(b)
    return h.hexdigest(), direct


def copy_file(src, dests, pool, tick=lambda n: None):
    """Reads src once, writes the missing copies, reads every copy back. Returns (md5, copies that differ, read directly?)."""
    new = [d for d in dests if not os.path.exists(d)]
    h = hashlib.md5()
    for d in new:
        os.makedirs(os.path.dirname(d), exist_ok=True)
    out = []
    try:
        for d in new:
            out.append(open(d + ".part", "wb"))
        with open(src, "rb") as f:
            while b := f.read(CHUNK):
                h.update(b)
                list(pool.map(lambda o: o.write(b), out))
                tick(len(b))
        for o in out:
            o.flush()
            os.fsync(o.fileno())
    except BaseException:
        for o in out:
            o.close()
            with contextlib.suppress(OSError):
                os.remove(o.name)
        raise
    for o in out:
        o.close()
    for d in new:
        shutil.copystat(src, d + ".part")
    checks = list(pool.map(disk_md5, [d + ".part" if d in new else d for d in dests]))
    bad = [d for d, (m, _) in zip(dests, checks) if m != h.hexdigest()]
    for d in new:
        if d in bad:
            os.remove(d + ".part")                  # our own bad copy, never a finished file
        else:
            if os.path.exists(d):                   # someone created it meanwhile
                raise FileExistsError(errno.EEXIST, "exists", d)
            os.rename(d + ".part", d)
    return h.hexdigest(), bad, all(x for _, x in checks)


def _manifest(root):
    try:
        with open(os.path.join(root, MANIFEST), encoding="utf-8") as f:
            return {l[34:].rstrip("\n"): l[:32] for l in f if len(l) > 34}
    except FileNotFoundError:
        return {}


def _save_manifest(root, new):
    data = _manifest(root) | new
    p = os.path.join(root, MANIFEST)
    with open(p + ".part", "w", encoding="utf-8", newline="\n") as f:
        f.writelines(f"{m} *{rel}\n" for rel, m in sorted(data.items()))
    os.replace(p + ".part", p)


def run(plan, progress=lambda done, total, name: None, stop=lambda: False):
    """Copies the plan. Returns one result per card: {card, role, verdict, copied, notes, errors}."""
    t, lay = TEXT[plan.lang], LAYOUT[plan.lang]
    for r in plan.roots:
        for s in [os.path.join(lay["photo"], "CAM1"), os.path.join(lay["video"], "CAM1"), os.path.join(lay["video"], "RECORDER"), lay["drone"], *lay["more"]]:
            os.makedirs(os.path.join(r, s), exist_ok=True)
    results, done, total = [], 0, plan.bytes
    with ThreadPoolExecutor(max(1, len(plan.roots))) as pool:
        for job in plan.jobs:
            errors, notes, sums, direct = [], [], [{} for _ in plan.roots], True
            handled = 0
            try:
                for item, rel in job.files:
                    if stop():
                        break
                    dests = [os.path.join(r, rel) for r in plan.roots]
                    start = done

                    def tick(n):
                        nonlocal done
                        if stop():
                            raise Stopped
                        done += n
                        progress(min(done, start + item.size), total, item.path)
                    try:
                        existed = {d for d in dests if os.path.exists(d)}
                        md5, bad, ok = copy_file(item.path, dests, pool, tick)
                        if bad and not set(bad) & existed:      # one more try before giving up on our own copy
                            md5, bad, ok = copy_file(item.path, dests, pool)
                        direct &= ok
                        for s, d in zip(sums, dests):
                            if d not in bad:
                                s[rel.replace(os.sep, "/")] = md5
                        errors += [t["differs" if d in existed else "mismatch"].format(f=d) for d in bad]
                    except Stopped:
                        break
                    except OSError as e:
                        errors.append(f"{item.path}: {e}")
                        if e.errno == errno.ENOSPC or not os.path.isdir(job.card.root):
                            break
                    handled += 1
                    done = start + item.size
                    progress(done, total, item.path)
            finally:
                for r, s in zip(plan.roots, sums):
                    try:
                        _save_manifest(r, s)
                    except OSError as e:
                        errors.append(f"{r}: {e}")
            if handled < len(job.files):
                errors.append(t["stopped"].format(n=len(job.files) - handled))
            c = job.card
            if len(plan.roots) < 2:
                notes.append(t["one_copy"])
            if plan.same_disk:
                notes.append(t["same_disk"])
            for key, what in (("other_day", job.left), ("unknown", c.unknown), ("unread", c.unread)):
                if what:
                    notes.append(t[key].format(n=len(what)))
            if not job.files:
                notes.append(t["nothing"])
            if not direct:
                notes.append(t["cached"])
            results.append(dict(card=c.label, role=job.role, copied=min(len(s) for s in sums), total=len(job.files), camera_files_skipped=c.index,
                                verdict="red" if errors else "yellow" if notes else "green", notes=notes, errors=errors,
                                not_copied=job.left + c.unknown + c.unread))
    return results


def verify(event, progress=lambda n, total, name: None):
    """Checks an event folder against its checksum list. Returns the problems found."""
    data = _manifest(event)
    if not data:
        raise Problem(f"no {MANIFEST} in {event}")
    bad = []
    for n, (rel, md5) in enumerate(data.items(), 1):
        p = os.path.join(event, *rel.split("/"))
        try:
            if disk_md5(p)[0] != md5:
                bad.append(f"changed: {rel}")
        except FileNotFoundError:
            bad.append(f"missing: {rel}")
        except OSError as e:
            bad.append(f"unreadable: {rel} ({e})")
        progress(n, len(data), rel)
    return bad


# ---------- settings ----------

def settings_path():
    base = os.environ.get("SD_ARCHIVE_HOME") or os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~/.config"), "SDArchive")
    return os.path.join(base, "settings.json")


def load_settings():
    s = {"cameras": {}, "lang": "ro" if (locale.getlocale()[0] or "").lower().startswith("ro") else "en", "to": "", "backup": ""}
    try:
        with open(settings_path(), encoding="utf-8") as f:
            s |= json.load(f)
    except (OSError, ValueError):
        pass
    return s


def save_settings(s):
    os.makedirs(os.path.dirname(settings_path()), exist_ok=True)
    with open(settings_path(), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=1, ensure_ascii=False)


def next_step(plan):
    """Commands for Wedding Auto Exposure, for the photos just copied."""
    p = os.path.join(plan.roots[0], LAYOUT[plan.lang]["photo"])
    return [f'.\\wae.exe learn "{p}" --label Red', f'.\\wae.exe apply "{p}" --dry-run']


# ---------- command line ----------

def _ask(text):
    try:
        return input(text).strip()
    except EOFError:
        return ""


def _copy(a, s, say):
    t = TEXT[a.lang]
    chosen, folders = {}, []
    for x in a.card:
        path, sep, role = x.rpartition("=")
        path, role = (path, role.upper()) if sep else (x, "")
        path = path + "\\" if re.fullmatch(r"[A-Za-z]:", path) else path
        if not os.path.isdir(path):
            raise Problem(t["missing"].format(p=path))
        folders.append(path)
        if role:
            chosen[card_key(path)] = role
    if a.all:
        keys = {card_key(f) for f in folders}
        folders += [r for r in find_cards([a.to, a.backup]) if card_key(r) not in keys]
    if not folders:
        raise Problem("no memory card found; use --all, or --card E:=CAM1")
    say("Reading cards...")
    cards = [scan(f) for f in folders]
    roles = suggest_roles(cards, s["cameras"]) | chosen
    unsure = [c.label for c in cards if not c.camera_id and c.key not in chosen and roles[c.key] != "RECORDER"]
    if a.yes and unsure and not a.dry_run:
        raise Problem("--yes needs --card PATH=CAM1 for cards whose camera is not recognised: " + ", ".join(unsure))
    plan = make_plan(cards, roles, a.event, a.date, [a.to, a.backup], a.lang)
    for j in plan.jobs:
        say(f"\n{j.card.label}  {j.card.camera_id or '?'}  ->  {j.role}")
        say(f"  {len(j.files)} files, {size_text(sum(i.size for i, _ in j.files))}")
        if j.files:
            times = [i.time for i, _ in j.files]
            say(f"  {_when(min(times))} - {_when(max(times))}")
            say(f"  {os.path.dirname(j.files[0][1])}")
        for w in j.warnings:
            say(f"  ! {w}")
        if j.left:
            say(f"  ! {t['other_day'].format(n=len(j.left))}")
        if j.card.unknown:
            say(f"  ! {t['unknown'].format(n=len(j.card.unknown))}")
    for w in plan.warnings:
        say(f"! {w}")
    say(f"\n{size_text(plan.bytes)} -> " + " + ".join(plan.roots))
    if a.dry_run:
        say("Dry run: nothing was written.")
        return 0, [dict(card=j.card.label, camera=j.card.camera_id, role=j.role, files=[r for _, r in j.files], left=j.left,
                        unknown=j.card.unknown, warnings=j.warnings) for j in plan.jobs]
    if not a.yes and _ask("Copy? (y/n) ").lower() not in ("y", "yes", "d", "da"):
        return 3, []
    s["cameras"] |= {c.camera_id: roles[c.key] for c in cards if c.camera_id}
    save_settings(s | {"to": a.to, "backup": a.backup or "", "lang": a.lang})
    last = [-1]

    def progress(done, total, name):
        pc = int(done * 100 / total) if total else 100
        if pc != last[0]:
            last[0] = pc
            print(f"\r{pc:3d}%  {os.path.basename(name)[:40]:40}", end="", file=sys.stderr, flush=True)
    res = run(plan, progress)
    print(file=sys.stderr)
    for r in res:
        say(f"\n[{r['verdict'].upper()}] {r['card']} -> {r['role']}: {r['copied']}/{r['total']}\n  {t[r['verdict']]}")
        for x in r["notes"] + r["errors"][:20]:
            say(f"  - {x}")
        for x in r["not_copied"][:10]:
            say(f"    {x}")
        if len(r["not_copied"]) > 10:
            say(f"    ... {len(r['not_copied']) - 10} more, see --json")
    say("\nNext, after you edit about 50 photos, with Wedding Auto Exposure:\n  " + "\n  ".join(next_step(plan)))
    colours = {r["verdict"] for r in res}
    return 1 if "red" in colours else 2 if "yellow" in colours else 0, res


def _date(x):
    for f in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return dt.datetime.strptime(x, f).date()
        except ValueError:
            pass
    raise argparse.ArgumentTypeError("use 2026-06-14")


def main(argv=None):
    s = load_settings()
    for stream in (sys.stdout, sys.stderr):
        if stream and hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="ingest", description="Copy memory cards to two places, verify every file, sort by camera.",
                                 epilog="Exit codes: 0 safe to format, 1 error, 2 copied but read the notes, 3 nothing done.")
    ap.error = lambda m: (ap.print_usage(sys.stderr), print("error:", m, file=sys.stderr), sys.exit(3))
    ap.add_argument("--version", action="version", version=VERSION)
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("list", help="show the cards that are connected")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("copy", help="copy cards into an event folder")
    p.add_argument("--all", action="store_true", help="every card that is connected")
    p.add_argument("--card", action="append", default=[], metavar="PATH[=CAM1]", help="one card or folder and its place: CAM1, CAM2, RECORDER, DRONE")
    p.add_argument("--event", required=True, help="name of the event folder")
    p.add_argument("--date", type=_date, help="only this day, until 06:00 the next morning")
    p.add_argument("--to", default=s["to"], help="main folder")
    p.add_argument("--backup", default=s["backup"], help="second copy, on another drive")
    p.add_argument("--lang", choices=list(TEXT), default=s["lang"])
    p.add_argument("--dry-run", action="store_true", help="show the plan, write nothing")
    p.add_argument("--yes", action="store_true", help="do not ask")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("verify", help="check an event folder again, months later")
    p.add_argument("folder")
    p.add_argument("--json", action="store_true")
    for x in sub.choices.values():
        x.error = ap.error
    a = ap.parse_args(argv)
    if not a.cmd:
        import window
        return window.main()
    say = (lambda *x: print(*x, file=sys.stderr)) if a.json else print
    try:
        if a.cmd == "list":
            cards = [scan(r) for r in find_cards()]
            roles = suggest_roles(cards, s["cameras"])
            out = [dict(path=c.root, name=c.label, camera=c.camera_id, place=roles[c.key], files=len(c.items), bytes=sum(i.size for i in c.items)) for c in cards]
            for x in out:
                say(f"{x['name']}  {x['camera'] or '?'}  ->  {x['place']}  {x['files']} files, {size_text(x['bytes'])}")
            if not out:
                say("no memory card found")
            code = 0
        elif a.cmd == "copy":
            code, out = _copy(a, s, say)
        else:
            out = verify(a.folder, lambda n, total, _: print(f"\r{n}/{total}", end="", file=sys.stderr, flush=True))
            print(file=sys.stderr)
            for x in out:
                say(x)
            say("problems: " + str(len(out)) if out else "OK: every file matches")
            code = 1 if out else 0
    except (Problem, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 3 if isinstance(e, Problem) else 1
    except KeyboardInterrupt:
        print("\nStopped. DO NOT FORMAT. Run the same command again to continue.", file=sys.stderr)
        return 1
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    return code


if __name__ == "__main__":
    sys.exit(main())

"""Run: py tests/test_ingest.py. Uses only temporary folders."""
import contextlib, datetime as dt, errno, hashlib, io, json, os, struct, sys, tempfile, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ingest

DAY = dt.date(2026, 6, 14)
NOON = dt.datetime(2026, 6, 14, 12)


def raw(model, serial, body=b"x"):
    """A minimal TIFF with a model and a serial number."""
    m, s = model.encode() + b"\0", serial.encode() + b"\0"
    exif = 8 + 2 + 24 + 4
    data = exif + 2 + 12 + 4
    b = b"II*\0" + struct.pack("<IH", 8, 2) + struct.pack("<HHII", 0x110, 2, len(m), data) + struct.pack("<HHII", 0x8769, 4, 1, exif) + b"\0" * 4
    b += struct.pack("<H", 1) + struct.pack("<HHII", 0xA431, 2, len(s), data + len(m)) + b"\0" * 4
    return b + m + s + body


def nikon_old(model, serial):
    """Serial number only in the Nikon maker note, as on a D750."""
    m, s = model.encode() + b"\0", serial.encode() + b"\0"
    exif, data = 38, 56
    note = data + len(m)
    b = b"II*\0" + struct.pack("<IH", 8, 2) + struct.pack("<HHII", 0x110, 2, len(m), data) + struct.pack("<HHII", 0x8769, 4, 1, exif) + b"\0" * 4
    mk = b"Nikon\0\x02\x11\0\0" + b"MM\0*" + struct.pack(">IH", 8, 1) + struct.pack(">HHII", 0x1D, 2, len(s), 26) + b"\0" * 4 + s
    return b + struct.pack("<H", 1) + struct.pack("<HHII", 0x927C, 7, len(mk), note) + b"\0" * 4 + m + mk


def put(root, rel, data, when=NOON):
    p = os.path.join(root, *rel.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(data)
    os.utime(p, (when.timestamp(),) * 2)
    return p


def tree(root):
    out = {}
    for d, _, names in os.walk(root):
        for n in names:
            p = os.path.join(d, n)
            out[os.path.relpath(p, root).replace(os.sep, "/")] = (hashlib.md5(open(p, "rb").read()).hexdigest(), os.stat(p).st_mtime_ns)
    return out


class Test(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = t.name
        self.a, self.b, self.to, self.bk = (os.path.join(self.t, x) for x in ("a", "b", "to", "bk"))
        for d in (self.a, self.b, self.to, self.bk):
            os.mkdir(d)
        e = mock.patch.dict(os.environ, SD_ARCHIVE_HOME=os.path.join(self.t, "home"))
        e.start()
        self.addCleanup(e.stop)

    def go(self, *roots, day=DAY, dests=None, roles=None, **kw):
        cards = [ingest.scan(r) for r in roots]
        plan = ingest.make_plan(cards, roles or ingest.suggest_roles(cards, {}), "Ana & Mihai", day, dests or [self.to, self.bk])
        self.assertEqual(plan.same_disk, not dests)
        plan.same_disk = False          # both test folders are on one drive; test_same_drive_is_yellow covers that case
        return ingest.run(plan, **kw)

    def out(self, d=None):
        return {k: v[0] for k, v in tree(os.path.join(d or self.to, "Ana & Mihai")).items() if k != ingest.MANIFEST}

    def test_two_cameras_two_copies_card_untouched(self):
        put(self.a, "DCIM/100NZ6_2/DSC_0001.NEF", raw("NIKON Z 6_2", "111") + os.urandom(9_000_001))
        put(self.a, "DCIM/100NZ6_2/DSC_0002.MOV", b"video")
        put(self.a, "DCIM/100NZ6_2/NC_FLLST.DAT", b"index")
        put(self.b, "DCIM/100ND750/DSC_0001.NEF", nikon_old("NIKON D750", "222"))
        before = tree(self.a), tree(self.b)
        r = self.go(self.a, self.b)
        self.assertEqual([x["verdict"] for x in r], ["green", "green"], r)
        self.assertEqual(before, (tree(self.a), tree(self.b)))
        self.assertEqual(set(self.out()), {"PHOTO_RAW/CAM1/100NZ6_2/DSC_0001.NEF", "VIDEO/CAM1/100NZ6_2/DSC_0002.MOV", "PHOTO_RAW/CAM2/100ND750/DSC_0001.NEF"})
        self.assertEqual(self.out(), self.out(self.bk))
        self.assertEqual(self.out()["PHOTO_RAW/CAM1/100NZ6_2/DSC_0001.NEF"], before[0]["DCIM/100NZ6_2/DSC_0001.NEF"][0])
        self.assertEqual(ingest.verify(os.path.join(self.to, "Ana & Mihai")), [])

    def test_camera_ids(self):
        self.assertEqual(ingest.photo_info(put(self.a, "x.nef", raw("NIKON Z 6_2", "6000001"))), ("NIKON Z 6_2", "6000001", None))
        self.assertEqual(ingest.photo_info(put(self.a, "y.nef", nikon_old("NIKON D750", "6000002"))), ("NIKON D750", "6000002", None))
        for junk in (b"", b"II", b"II*\0\xff\xff\xff\xff", b"\xff\xd8no exif", os.urandom(500)):
            ingest.photo_info(put(self.a, "z.nef", junk))        # must not crash

    def test_same_names_on_two_cards_of_one_camera(self):
        put(self.a, "PRIVATE/M4ROOT/CLIP/C0001.MP4", b"first")
        put(self.b, "PRIVATE/M4ROOT/CLIP/C0001.MP4", b"second")
        cards = [ingest.scan(self.a), ingest.scan(self.b)]
        roles = {c.key: "CAM1" for c in cards}
        for _ in range(2):      # the second run must find the same places and add nothing
            r = self.go(self.a, self.b, roles=roles)
            self.assertEqual([x["verdict"] for x in r], ["green", "green"], r)
            self.assertEqual(set(self.out()), {"VIDEO/CAM1/C0001.MP4", "VIDEO/CAM1/card2/C0001.MP4"})

    def test_day_filter_and_unknown_files_are_yellow(self):
        for n, h in (("A", dt.datetime(2026, 6, 14, 5, 59)), ("B", NOON), ("C", dt.datetime(2026, 6, 15, 5, 59)), ("D", dt.datetime(2026, 6, 15, 6))):
            put(self.a, f"DCIM/1/{n}.NEF", raw("CAMERA X", "10001"), h)
        r = self.go(self.a)[0]
        self.assertEqual((r["verdict"], len(r["not_copied"])), ("yellow", 2))
        self.assertEqual({k[-5] for k in self.out()}, {"B", "C"})
        put(self.b, "DCIM/1/A.NEF", raw("CAMERA Y", "10001"))
        put(self.b, "DCIM/1/A.XYZ", b"?")
        self.assertEqual(self.go(self.b)[0]["verdict"], "yellow")

    def test_one_copy_is_yellow(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        self.assertEqual(self.go(self.a, dests=[self.to])[0]["verdict"], "yellow")

    def test_same_drive_is_yellow(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        c = ingest.scan(self.a)
        self.assertEqual(ingest.run(ingest.make_plan([c], {c.key: "CAM1"}, "E", DAY, [self.to, self.bk]))[0]["verdict"], "yellow")

    def test_damaged_copy_is_red(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        real = ingest.disk_md5
        with mock.patch.object(ingest, "disk_md5", lambda p: ("0" * 32, True) if p.startswith(self.bk) else real(p)):
            r = self.go(self.a)[0]
        self.assertEqual(r["verdict"], "red")
        self.assertEqual(self.out(self.bk), {})

    def test_existing_file_is_never_overwritten(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001", b"card"))
        mine = put(self.to, "Ana & Mihai/PHOTO_RAW/CAM1/1/A.NEF", raw("CAMERA X", "10001", b"mine"))       # same size and time, other content
        r = self.go(self.a)[0]
        self.assertEqual(r["verdict"], "red")
        self.assertTrue(open(mine, "rb").read().endswith(b"mine"))
        put(self.to, "Ana & Mihai/PHOTO_RAW/CAM1/1/A.NEF", b"other size")
        self.assertEqual(self.go(self.a)[0]["verdict"], "green")            # goes to 1_card2
        self.assertEqual(open(mine, "rb").read(), b"other size")

    def test_stop_and_continue(self):
        for n in range(4):
            put(self.a, f"DCIM/1/{n}.NEF", raw("CAMERA X", "10001", bytes([n])))
        calls = iter([False] * 4 + [False, True])        # two whole files, then in the middle of the third
        r = self.go(self.a, stop=lambda: next(calls))[0]
        self.assertFalse([k for k in tree(self.to) if k.endswith(".part")])
        self.assertEqual((r["verdict"], r["copied"]), ("red", 2))
        put(self.to, "Ana & Mihai/PHOTO_RAW/CAM1/1/2.NEF.part", b"left over")
        r = self.go(self.a)[0]
        self.assertEqual((r["verdict"], r["copied"]), ("green", 4), r)
        self.assertEqual(len(self.out()), 4)

    def test_card_removed_and_full_disk_are_red(self):
        for n in range(3):
            put(self.a, f"DCIM/1/{n}.NEF", raw("CAMERA X", "10001"))
        for err in (OSError(errno.ENOSPC, "full"), OSError(errno.EIO, "gone")):
            with mock.patch.object(ingest, "copy_file", side_effect=err):
                self.assertEqual(self.go(self.a)[0]["verdict"], "red")
        cards = [ingest.scan(self.a)]
        with mock.patch.object(ingest.shutil, "disk_usage", return_value=mock.Mock(free=10)), self.assertRaises(ingest.Problem):
            ingest.make_plan(cards, {cards[0].key: "CAM1"}, "E", None, [self.to])

    def test_unreadable_folder_is_not_green(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        real = os.walk

        def walk(top, onerror=None, **k):
            onerror(OSError(errno.EACCES, "no", os.path.join(top, "DCIM", "2")))
            yield from real(top, onerror=onerror, **k)
        with mock.patch.object(ingest.os, "walk", walk):
            c = ingest.scan(self.a)
        self.assertEqual(ingest.run(ingest.make_plan([c], {c.key: "CAM1"}, "Ana & Mihai", DAY, [self.to, self.bk]))[0]["verdict"], "yellow")

    def test_bad_destinations(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        c = [ingest.scan(self.a)]
        for event, dests in (("E", [self.a]), ("E", [os.path.join(self.a, "DCIM")]), ("E", [self.to, self.to]), ("E", []), ("a/b", [self.to]), ("..", [self.to]), ("E", [self.t + "/none"])):
            with self.assertRaises(ingest.Problem, msg=f"{event} {dests}"):
                ingest.make_plan(c, {c[0].key: "CAM1"}, event, None, dests)

    def test_clock_warnings(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        put(self.b, "DCIM/1/A.NEF", raw("CAMERA Y", "20002"), NOON + dt.timedelta(hours=5))
        cards = [ingest.scan(self.a), ingest.scan(self.b)]
        roles = ingest.suggest_roles(cards, {"CAMERA Y #20002": "CAM1"})
        self.assertEqual(list(roles.values()), ["CAM2", "CAM1"])
        self.assertTrue(any("CAM1" in w for w in ingest.make_plan(cards, roles, "E", DAY, [self.to]).warnings))
        self.assertTrue(ingest.make_plan(cards, roles, "E", dt.date(2020, 1, 1), [self.to]).jobs[0].warnings)

    def test_photo_time_comes_from_exif(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"), dt.datetime(2026, 6, 15, 6, 30))      # the file time says next day
        with mock.patch.object(ingest, "photo_info", return_value=("CAMERA X", "10001", dt.datetime(2026, 6, 15, 5, 30).timestamp())):
            c = ingest.scan(self.a)
        self.assertEqual(len(ingest.make_plan([c], {c.key: "CAM1"}, "E", DAY, [self.to]).jobs[0].files), 1)

    def test_direct_read_matches(self):
        for n in (0, 1, 4096, ingest.CHUNK, ingest.CHUNK + 5):
            p = put(self.a, "f", os.urandom(n))
            self.assertEqual(ingest.disk_md5(p)[0], hashlib.md5(open(p, "rb").read()).hexdigest())

    def test_card_with_new_photos_is_a_new_card(self):
        """Taken out after a green verdict, used again, put back: the old verdict must not stay."""
        disk = lambda used: mock.patch("shutil.disk_usage", return_value=mock.Mock(used=used))
        with mock.patch("os.path.ismount", return_value=True):
            with disk(100):
                before = ingest.card_key(self.a)
                self.assertEqual(before, ingest.scan(self.a).key)
            with disk(200):
                self.assertNotEqual(before, ingest.card_key(self.a))

    @unittest.skipUnless(ingest.WIN, "Windows drive letters")
    def test_private_folder_on_a_fixed_drive_is_not_a_card(self):
        k = mock.Mock(**{"GetLogicalDrives.return_value": 0b11 << 23})      # X: and Y:
        for kind, names, found in ((3, ["Private"], []), (3, ["DCIM"], ["X:\\", "Y:\\"]), (2, ["PRIVATE"], ["X:\\", "Y:\\"])):
            k.GetDriveTypeW.return_value = kind
            with mock.patch("ctypes.windll", mock.Mock(kernel32=k)), mock.patch("os.listdir", return_value=names):
                self.assertEqual(ingest.find_cards(), found)

    def test_command_line(self):
        put(self.a, "DCIM/1/A.NEF", raw("CAMERA X", "10001"))
        base = ["copy", "--card", self.a, "--event", "Ana & Mihai", "--to", self.to, "--backup", self.bk, "--lang", "en", "--json"]

        def cli(*a):
            o = io.StringIO()
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(io.StringIO()):
                try:
                    return ingest.main(list(a)), o.getvalue()
                except SystemExit as e:
                    return e.code, o.getvalue()
        self.assertEqual(cli(*base, "--dry-run")[0], 0)
        self.assertEqual(os.listdir(self.to), [])
        code, text = cli(*base, "--yes")
        self.assertEqual((code, json.loads(text)[0]["verdict"]), (2, "yellow"))
        event = os.path.join(self.to, "Ana & Mihai")
        self.assertEqual(cli("verify", event)[0], 0)
        put(event, "PHOTO_RAW/CAM1/1/A.NEF", b"damaged")
        self.assertEqual(cli("verify", event)[0], 1)
        self.assertEqual(cli("copy")[0], 3)
        put(self.b, "DCIM/1/A.MP4", b"v")
        self.assertEqual(cli("copy", "--card", self.b, "--event", "E", "--to", self.to, "--yes")[0], 3)      # unknown camera, no guessing


if __name__ == "__main__":
    unittest.main()

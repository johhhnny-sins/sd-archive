"""The window. All the work is done by ingest.py."""
import datetime as dt, os, queue, sys, threading, tkinter as tk
from tkinter import filedialog, messagebox, ttk
import ingest

UI = {
    "en": dict(title="Wedding Card Ingest", cards="Memory cards", hint="Insert the cards, all at once or one by one. They appear here.", event="Event name", date="Date",
               date_hint="YYYY-MM-DD, until 06:00 the next morning. Empty = everything on the card", to="Copy to", backup="Second copy", choose="Choose...", start="Copy and verify", stop="Stop",
               card="Card", camera="Camera", files="Files", size="Size", place="Folder", state="Status", ready="ready", reading="reading...", working="copying...", bad_date="Write the date as 2026-06-14.",
               none="Insert a memory card first.", confirm="Start copying?", change="Select a card, then choose its folder:", left="{t} left",
               quit="Copying is not finished. Stop it and close?", details="Details", next="After you edit about 50 photos, Wedding Auto Exposure can do the rest:", add="Add folder..."),
    "ro": dict(title="Wedding Card Ingest", cards="Carduri de memorie", hint="Bagă toate cardurile odată sau pe rând. Apar aici.", event="Numele evenimentului", date="Data",
               date_hint="AAAA-LL-ZZ, până la 06:00 dimineața următoare. Gol = tot ce e pe card", to="Copiază în", backup="A doua copie", choose="Alege...", start="Copiază și verifică", stop="Oprește",
               card="Card", camera="Aparat", files="Fișiere", size="Mărime", place="Folder", state="Stare", ready="pregătit", reading="citesc...", working="copiez...", bad_date="Scrie data ca 2026-06-14.",
               none="Bagă întâi un card de memorie.", confirm="Pornesc copierea?", change="Selectează un card, apoi alege folderul lui:", left="încă {t}",
               quit="Copierea nu e gata. O opresc și închid?", details="Detalii", next="După ce editezi vreo 50 de poze, Wedding Auto Exposure le poate face pe rest:", add="Adaugă folder..."),
}
COLOURS = {"green": ("#1B7F3B", "✔"), "yellow": ("#8A5A00", "!"), "red": ("#B3261E", "✖")}
PLACES = [f"CAM{n}" for n in range(1, 7)] + ["RECORDER", "DRONE"]


class Window:
    def __init__(self, root):
        self.root, self.s = root, ingest.load_settings()
        self.cards, self.roles, self.state, self.extra, self.bad = {}, {}, {}, [], set()
        self.q, self.halt, self.busy, self.scanning, self.began = queue.Queue(), threading.Event(), False, False, None
        self.lang = tk.StringVar(value=self.s["lang"])
        self.event, self.date = tk.StringVar(), tk.StringVar()
        self.to, self.backup, self.place = tk.StringVar(value=self.s["to"]), tk.StringVar(value=self.s["backup"]), tk.StringVar()
        root.geometry("900x680")
        root.minsize(760, 560)
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.build()
        self.poll()
        self.look()

    def t(self, key):
        return UI[self.lang.get()][key]

    def build(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.root.title(self.t("title"))
        f = ttk.Frame(self.root, padding=16)
        f.pack(fill="both", expand=True)
        f.columnconfigure(1, weight=1)
        f.rowconfigure(2, weight=2)
        f.rowconfigure(10, weight=1)
        ttk.Label(f, text=self.t("cards"), font=("Segoe UI", 13, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        lang = ttk.Frame(f)
        lang.grid(row=0, column=2, sticky="e")
        self.langs = [ttk.Radiobutton(lang, text=x.upper(), value=x, variable=self.lang, command=self.change_lang) for x in UI]
        for b in self.langs:
            b.pack(side="left", padx=4)
        ttk.Label(f, text=self.t("hint")).grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 6))
        box = ttk.Frame(f)
        box.grid(row=2, column=0, columnspan=3, sticky="nsew")
        cols = dict(card=190, camera=210, files=70, size=80, place=90, state=130)
        self.table = ttk.Treeview(box, columns=list(cols), show="headings", height=6, selectmode="browse")
        for c, w in cols.items():
            self.table.heading(c, text=self.t(c))
            self.table.column(c, width=w, anchor="e" if c in ("files", "size") else "w")
        for c, (colour, _) in COLOURS.items():
            self.table.tag_configure(c, foreground=colour)
        bar = ttk.Scrollbar(box, command=self.table.yview)
        self.table.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.selected)
        line = ttk.Frame(f)
        line.grid(row=3, column=0, columnspan=3, sticky="ew", pady=8)
        ttk.Label(line, text=self.t("change")).pack(side="left")
        self.combo = ttk.Combobox(line, values=PLACES, textvariable=self.place, width=11, state="readonly")
        self.combo.pack(side="left", padx=8)
        self.combo.bind("<<ComboboxSelected>>", self.set_place)
        self.add = ttk.Button(line, text=self.t("add"), command=self.add_folder)
        self.add.pack(side="right")
        self.inputs = []
        for row, (key, var) in enumerate((("event", self.event), ("date", self.date), ("to", self.to), ("backup", self.backup)), 4):
            ttk.Label(f, text=self.t(key)).grid(row=row, column=0, sticky="w", padx=(0, 10), pady=3)
            e = ttk.Entry(f, textvariable=var)
            e.grid(row=row, column=1, sticky="ew")
            self.inputs.append(e)
            if key == "date":
                e.configure(width=14)
                e.grid(sticky="w")
                ttk.Label(f, text=self.t("date_hint")).grid(row=row, column=1, columnspan=2, sticky="w", padx=(120, 0))
            elif key != "event":
                b = ttk.Button(f, text=self.t("choose"), command=lambda v=var: v.set(filedialog.askdirectory() or v.get()))
                b.grid(row=row, column=2, padx=(8, 0))
                self.inputs.append(b)
        line = ttk.Frame(f)
        line.grid(row=8, column=0, columnspan=3, sticky="ew", pady=(10, 4))
        self.button = ttk.Button(line, text=self.t("start"), command=self.start)
        self.button.pack(side="left", ipadx=12, ipady=4)
        self.bar = ttk.Progressbar(line, maximum=1000)
        self.bar.pack(side="left", fill="x", expand=True, padx=10)
        self.status = ttk.Label(f)
        self.status.grid(row=9, column=0, columnspan=3, sticky="w")
        box = ttk.Frame(f)
        box.grid(row=10, column=0, columnspan=3, sticky="nsew", pady=(4, 0))
        self.log = tk.Text(box, height=8, wrap="word", state="disabled", font=("Segoe UI", 10), relief="flat", padx=8, pady=6)
        bar = ttk.Scrollbar(box, command=self.log.yview)
        self.log.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.log.pack(fill="both", expand=True)
        for c, (colour, _) in COLOURS.items():
            self.log.tag_configure(c, foreground=colour, font=("Segoe UI", 11, "bold"))
        self.fill()

    def change_lang(self):
        self.build()

    def write(self, text, tag=()):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n", tag)
        self.log.configure(state="disabled")
        self.log.see("end")

    def fill(self):
        chosen = self.table.selection()
        self.table.delete(*self.table.get_children())
        for k, c in self.cards.items():
            state = self.state.get(k, "ready")
            shown = f"{COLOURS[state][1]} {ingest.TEXT[self.lang.get()][state].split(':')[0]}" if state in COLOURS else self.t(state)
            self.table.insert("", "end", iid=repr(k), tags=(state,), values=(c.label, c.camera_id or "?", len(c.items), ingest.size_text(sum(i.size for i in c.items)), self.roles[k], shown))
        for x in chosen:
            if self.table.exists(x):
                self.table.selection_set(x)

    def current(self):
        s = self.table.selection()
        return next((k for k in self.cards if s and repr(k) == s[0]), None)

    def selected(self, _=None):
        if k := self.current():
            self.place.set(self.roles[k])

    def set_place(self, _=None):
        if (k := self.current()) and not self.busy:
            self.roles[k] = self.place.get()
            self.fill()

    def add_folder(self):
        if d := filedialog.askdirectory():
            self.extra.append(os.path.normpath(d))

    def look(self):
        """Every two seconds: which cards came or went."""
        if not self.busy and not self.scanning:
            self.scanning = True
            threading.Thread(target=self.find, args=(set(self.cards), [self.to.get(), self.backup.get()], list(self.extra)), daemon=True).start()
        self.root.after(2000, self.look)

    def find(self, have, dests, extra):
        keys = {}
        for r in ingest.find_cards(dests) + extra:
            try:
                keys[ingest.card_key(r)] = r
            except OSError:
                pass
        new = {}
        for k, r in keys.items():
            if k not in have:
                self.q.put(("reading", r))
                try:
                    new[k] = ingest.scan(r)
                except OSError as e:
                    self.q.put(("error", f"{r}: {e}"))
        self.q.put(("found", set(keys), new))

    def start(self):
        if self.busy:
            self.halt.set()
            return
        try:
            day = dt.date.fromisoformat(self.date.get().strip()) if self.date.get().strip() else None
        except ValueError:
            return messagebox.showwarning(self.t("title"), self.t("bad_date"))
        cards = [c for k, c in self.cards.items() if self.state.get(k) != "green"]
        if not cards or self.scanning and not self.cards:
            return messagebox.showinfo(self.t("title"), self.t("none"))
        try:
            plan = ingest.make_plan(cards, self.roles, self.event.get(), day, [self.to.get().strip(), self.backup.get().strip()], self.lang.get())
        except (ingest.Problem, OSError) as e:
            return messagebox.showwarning(self.t("title"), str(e))
        t = ingest.TEXT[self.lang.get()]
        lines = []
        for j in plan.jobs:
            lines.append(f"{j.card.label} → {j.role}: {len(j.files)} {self.t('files').lower()}, {ingest.size_text(sum(i.size for i, _ in j.files))}")
            lines += ["   ! " + w for w in j.warnings] + (["   ! " + t["other_day"].format(n=len(j.left))] if j.left else [])
        lines += ["! " + w for w in plan.warnings] + ["", *plan.roots, "", self.t("confirm")]
        if not messagebox.askokcancel(self.t("title"), "\n".join(lines)):
            return
        self.s["cameras"] |= {c.camera_id: self.roles[c.key] for c in cards if c.camera_id}
        self.s |= {"to": self.to.get(), "backup": self.backup.get(), "lang": self.lang.get()}
        try:
            ingest.save_settings(self.s)
        except OSError as e:
            self.write(str(e))
        for c in cards:
            self.state[c.key] = "working"
        self.halt.clear()
        self.set_busy(True)
        self.fill()
        threading.Thread(target=self.work, args=(plan,), daemon=True).start()

    def set_busy(self, on):
        self.busy = on
        self.began = dt.datetime.now() if on else None
        self.button.configure(text=self.t("stop" if on else "start"))
        for w in self.inputs + self.langs + [self.add]:
            w.configure(state="disabled" if on else "normal")
        self.combo.configure(state="disabled" if on else "readonly")

    def work(self, plan):
        try:
            self.q.put(("done", plan, ingest.run(plan, lambda *a: self.q.put(("progress", *a)), self.halt.is_set)))
        except Exception as e:          # never leave the window saying "copying" after a failure
            self.q.put(("failed", plan, f"{type(e).__name__}: {e}"))

    def poll(self):
        last = None
        while True:
            try:
                m = self.q.get_nowait()
            except queue.Empty:
                break
            if m[0] == "progress":
                last = m
                continue
            self.handle(*m)
        if last and self.busy:
            _, done, total, name = last
            self.bar["value"] = 1000 * done / total if total else 1000
            spent = (dt.datetime.now() - self.began).total_seconds()
            left = f"{dt.timedelta(seconds=int(spent * (total - done) / done))}" if done and spent > 5 else ""
            self.status.configure(text=f"{ingest.size_text(done)} / {ingest.size_text(total)}   {os.path.basename(name)}   " + (self.t("left").format(t=left) if left else ""))
        self.root.after(100, self.poll)

    def handle(self, what, *a):
        if what == "reading":
            self.status.configure(text=f"{a[0]} {self.t('reading')}")
        elif what == "error":
            self.write(a[0])
        elif what == "found":
            here, new = a
            self.scanning = False
            if self.busy:
                return
            gone = [k for k in self.cards if k not in here]
            for k in gone:
                del self.cards[k], self.roles[k]
                self.state.pop(k, None)
            if new:
                known = dict(self.s["cameras"]) | {c.camera_id or repr(k): self.roles[k] for k, c in self.cards.items()}
                self.cards |= new
                self.roles |= ingest.suggest_roles(new.values(), known)
            if new or gone:
                self.status.configure(text="")
                self.fill()
        elif what == "failed":
            for j in a[0].jobs:
                self.state[j.card.key] = "red"
            self.set_busy(False)
            self.fill()
            self.write(ingest.TEXT[self.lang.get()]["red"], "red")
            self.write(a[1])
        elif what == "done":
            plan, results = a
            t = ingest.TEXT[self.lang.get()]
            self.set_busy(False)
            self.status.configure(text="")
            for j, r in zip(plan.jobs, results):
                self.state[j.card.key] = r["verdict"]
                self.write(f"{COLOURS[r['verdict']][1]} {r['card']} → {r['role']}  {r['copied']}/{r['total']}  {t[r['verdict']]}", r["verdict"])
                for x in r["notes"] + r["errors"][:20] + r["not_copied"][:10]:
                    self.write("    " + x)
            self.write("\n" + self.t("next") + "\n    " + "\n    ".join(ingest.next_step(plan)))
            self.fill()

    def close(self):
        if self.busy:
            if not messagebox.askyesno(self.t("title"), self.t("quit")):
                return
            self.halt.set()
        self.root.destroy()


def main():
    if os.name == "nt":
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    root = tk.Tk()
    if os.name == "nt":
        root.tk.call("tk", "scaling", root.winfo_fpixels("1i") / 72)
    Window(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())

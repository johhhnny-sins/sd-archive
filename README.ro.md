# SD Archive: backup verificat pentru carduri SD, după ședințe foto și video

![O mână care ține un card SD în fața titlului SD Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

SD Archive e un program gratuit de Windows pentru fotografi și videografi. Copiază cardurile SD pe două discuri deodată, verifică cu MD5 fiecare poză, filmare și sunet și îți spune ce card poți formata. Rulează pe PC-ul tău, nu încarcă nimic pe internet și **nu șterge niciodată nimic de pe card**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Descarc%C4%83_pentru_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Las%C4%83_un_bac%C8%99i%C8%99-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Mereu verificat**: ambele copii sunt recitite de pe disc și comparate cu MD5
- **Gratuit, și pentru ședințe plătite**: două copii deodată, fără licență de cumpărat
- **Făcut pentru evenimente**: poate lua doar ziua evenimentului, până la 06:00, și te avertizează când ceasul unui aparat pare greșit

> [!NOTE]
> **Versiune de început (0.1).** La primele evenimente, verifică și tu copiile înainte să formatezi un card.

✅ **Descarcă toate cardurile**, odată sau pe rând<br>
✅ **Face a doua copie** pe alt disc, în același timp<br>
✅ **Verifică ambele copii** cu MD5, recitite de pe disc<br>
✅ **Aranjează folderele** pe eveniment și aparat: poze, video, sunet, dronă<br>
✅ **Dă un rezultat clar** pentru fiecare card: verde, galben sau roșu<br>
✅ **Fereastră sau linie de comandă (CLI)**: același motor, cu `--json` pentru scripturi

![Fereastra după trei carduri](images/window.ro.png)

![Demo: SD Archive](images/demo.gif)

## Ce s-a testat

| Ce | Stare |
|---|---|
| Copiere, verificare, oprire, reluare | Teste automate, plus 120 de NEF-uri reale și 3 filme de pe Nikon Z6 II și D750, comparate cu alt instrument MD5 |
| Carduri reale în cititor | Testat de autor |
| Canon, Sony, Fujifilm, DJI | **Încă netestat.** Aparatul nu e recunoscut din fișiere CR3 sau de pe carduri doar cu video: alegi tu folderul |
| Mac și Linux | **Netestat** |

## Cerințe și dependențe

| Ce | Obligatoriu? | Detalii |
|---|---|---|
| Windows 10 sau 11, pe 64 de biți | Da | Testat pe Windows 11 |
| Cititor de carduri | Da | Cardul trebuie să apară în Windows ca disc sau ca folder pe care îl poți adăuga |
| Două discuri diferite, cu loc destul | Recomandat | Cu o singură copie, rezultatul rămâne galben |
| Internet | Doar la descărcare | Nu se încarcă nimic |
| [Python](https://www.python.org/downloads/) 3.11 sau mai nou | Doar ca să rulezi codul | ZIP-ul nu are nevoie de el. Nu se instalează niciun pachet Python. |
| PyInstaller | Doar ca să construiești `.exe`-ul | Îl instalează `build.ps1` |

## Pornire rapidă

![Patru pași: bagi cardurile, alegi două discuri, copiezi, formatezi când e verde](images/steps.png)

1. Extrage tot ZIP-ul, apoi deschide `SDArchive.exe`. Nu e semnat, deci Windows poate afișa un avertisment.
2. Bagă cardurile. Scrie numele evenimentului și data, apoi alege două foldere de pe **discuri diferite**.
3. Verifică folderul ales pentru fiecare card: `CAM1`, `CAM2`, `RECORDER` sau `DRONE`. Ține minte aparatele după serie.
4. Apasă **Copiază și verifică**.

| Rezultat | Ce înseamnă |
|---|---|
| **Verde** | Toate pozele, filmările și sunetele sunt verificate în ambele locuri. Poți formata cardul. |
| **Galben** | Copiile sunt bune, dar a rămas ceva pe card sau lipsește a doua copie pe alt disc. Îți spune ce. |
| **Roșu** | Ceva nu a mers. Nu formata. |

Dacă se oprește la jumătate, pornește din nou: continuă de unde a rămas.

## Foldere

```
Ana & Mihai/
  FOTO_RAW/CAM1/111NZ6_2/    FOTO_RAW/CAM2/    FOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONA/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

Cu `--lang ro`, sau cu RO în fereastră, folderele au nume românești: `FOTO_RAW`, `DRONA`, `FOTO_DNG`.

## Ce îți protejează pozele

- Nu scrie pe card, nu șterge de pe el și nu îl formatează niciodată.
- Nu suprascrie niciun fișier. Dacă există altul cu același nume, cel nou primește folderul lui sau cardul devine roșu.
- După scriere, recitește ambele copii **de pe disc**, nu din memoria Windows, și compară MD5 cu cardul. Dacă un disc nu permite asta, îți spune.
- Te avertizează când ceasul unui aparat pare greșit cu ore sau zile. O diferență de câteva minute nu se poate detecta.
- Fișierele mici pe care aparatul le face pentru el (`.DAT`, `.THM`, `.LRV`, `.BIM` și altele) sunt numărate, dar nu copiate.

## Linie de comandă

Dacă ai [Python](https://www.python.org/downloads/) 3.11 sau mai nou, nu mai instalezi nimic. ZIP-ul pentru Windows conține și `ingest.exe`, cu aceleași comenzi, fără Python: `.\ingest.exe list`.

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # deschide fereastra
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Nunti --backup E:\Backup --lang ro --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Nunti --backup E:\Backup --lang ro
py ingest.py verify "D:\Nunti\Ana & Mihai"
```

- `--dry-run` arată planul și nu scrie nimic. `--yes` nu mai întreabă. `--json` e pentru scripturi.
- `--date` ia ziua aceea până la 06:00 dimineața următoare. Fără ea se copiază tot cardul.
- `verify` verifică din nou un eveniment, și după luni, după lista `_checksums.md5`.
- Coduri de ieșire: `0` verde, `1` roșu, `2` galben, `3` nu s-a făcut nimic.

## Cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) (în engleză) îi explică agentului cum copiază cardurile în siguranță. Codex îl citește singur, iar Claude Code îl încarcă prin `CLAUDE.md`. În orice alt program, cere-i întâi să citească `AGENTS.md`.

Pornește programul în folderul `sd-archive`, apoi lipește:

> Citește AGENTS.md. Cardurile mele sunt în cititor. Arată-mi ce e pe ele, fă o simulare pentru evenimentul „Ana & Mihai” pe D: și E: și întreabă-mă înainte să copiezi.

## Parte dintr-un flux de lucru

| Pas | Unealtă |
|---|---|
| **1. Descarci, faci backup, aranjezi** | **SD Archive** (aceasta) |
| **2. Editezi vreo 50 de poze** | Tu, în Lightroom Classic |
| **3. Expunere și temperatură pe rest** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), tot gratuit |

După copiere, SD Archive îți dă comenzile pentru pasul 3, cu folderul completat.

## Față de alte programe

| Unealtă | Preț | Descărcare pentru Windows |
|---|---|---|
| **SD Archive** | **Gratuit** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | Gratuit | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

Verificat pe 30 decembrie 2026. SD Archive și Ingesto recitesc mereu copiile și le compară. OffShoot compară implicit doar mărimea fișierelor; verificarea completă se alege din setări. Ingesto și OffShoot sunt făcute pentru echipe video și scriu și rapoarte MHL.

## Alternative

[Ingesto](https://github.com/noar-justedit/ingesto) și [Stow](https://www.lumirastudio.com/stow/) sunt gratuite și făcute pentru echipe video. Alege-le dacă ai nevoie de liste MHL sau rapoarte PDF. SD Archive e făcut pentru fotografi și echipe mici care vor o fereastră simplă și foldere gata făcute.

## Întrebări frecvente

**Îmi șterge sau îmi formatează cardurile?** Nu. Doar le citește. Formatezi tu cardul, în aparat, după ce vezi verde.

**Îmi încarcă pozele undeva?** Nu. Totul rămâne pe PC-ul și pe discurile tale.

**Merge și cu un singur disc?** Da, dar rezultatul rămâne galben, pentru că o singură copie nu e backup.

**Nu îmi recunoaște aparatul. Ce fac?** Selectezi cardul și îi alegi folderul, de exemplu `CAM1`. Copierea și verificarea merg la fel.

**Cardul nu apare în listă.** Verifică dacă Windows îl arată ca disc sau apasă **Adaugă folder...** și alege-l.

**Windows spune că mi-a protejat PC-ul.** Programul nu e semnat. Poți citi întâi codul de aici, apoi alegi **Mai multe informații → Executare oricum**, sau rulezi `py ingest.py`.

## Alte unelte gratuite

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Deschide un [issue](../../issues) cu modelul aparatului, tipurile de fișiere de pe card, versiunea de Windows și rezultatul primit. Te rog să nu publici pozele clienților sau `settings.json`, care conține seriile aparatelor tale.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu mărcile de aparate sau programe numite aici.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/map-memory-card-technology-1189403/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).

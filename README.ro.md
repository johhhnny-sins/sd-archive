# SD Archive pentru ședințe foto și video

[English](README.md) · **Română**

Descarci rapid cardurile SD după orice ședință foto sau video: evenimente, corporate, nunți, botezuri, studio. Gratuit, rulează pe PC-ul tău și nu încarcă nimic pe internet.

✅ **Descarcă toate cardurile**, odată sau pe rând<br>
✅ **Face a doua copie** pe alt disc, în același timp<br>
✅ **Verifică fiecare fișier** cu MD5, pe ambele discuri<br>
✅ **Aranjează folderele** pe eveniment și aparat: poze, video, sunet, dronă<br>
✅ **Îți spune ce card poți formata**. Nu șterge niciodată nimic de pe card<br>
✅ **Fereastră sau linie de comandă (CLI)**: același motor, cu `--json` pentru scripturi

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Descarc%C4%83_pentru_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/Ofer%C4%83--mi_o_cafea-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Oferă-mi o cafea" height="46"></a>
</p>

> [!NOTE]
> **Versiune de început (0.1).** La primele evenimente, verifică și tu copiile înainte să formatezi un card.

![Fereastra după trei carduri](images/window.ro.png)

## Parte dintr-un flux de lucru

| Pas | Unealtă |
|---|---|
| **1. Descarci, faci backup, aranjezi** | **SD Archive** (aceasta) |
| **2. Editezi vreo 50 de poze** | Tu, în Lightroom Classic |
| **3. Expunere și temperatură pe rest** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), tot gratuit |

După copiere, SD Archive îți dă comenzile pentru pasul 3, cu folderul completat.

## Folosire

1. Bagă toate cardurile odată sau pe rând.
2. Scrie numele evenimentului și data, apoi alege două foldere de pe **discuri diferite**.
3. Verifică folderul ales pentru fiecare card: `CAM1`, `CAM2`, `RECORDER` sau `DRONE`. Ține minte aparatele după serie.
4. Apasă **Copiază și verifică**.

Din ZIP: extrage tot, apoi deschide `SDArchive.exe`. Nu e semnat, deci Windows poate afișa un avertisment.

| Rezultat | Ce înseamnă |
|---|---|
| **Verde** | Toate pozele, filmările și sunetele sunt verificate în ambele locuri. Poți formata cardul. |
| **Galben** | Copiile sunt bune, dar a rămas ceva pe card sau lipsește al doilea disc. Îți spune ce. |
| **Roșu** | Ceva nu a mers. Nu formata. |

Dacă se oprește la jumătate, pornește din nou: continuă de unde a rămas.

## Linie de comandă, fără instalare

Ai nevoie doar de [Python](https://www.python.org/downloads/) 3.11 sau mai nou. Nu se instalează niciun pachet. ZIP-ul pentru Windows conține și `ingest.exe`, cu aceleași comenzi, fără Python: `.\ingest.exe list`.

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

## Ce îți protejează pozele

- Nu scrie pe card, nu șterge de pe el și nu îl formatează niciodată.
- Nu suprascrie niciun fișier. Dacă există altul cu același nume, cel nou primește folderul lui sau cardul devine roșu.
- După scriere, recitește ambele copii **de pe disc**, nu din memoria Windows, și compară MD5 cu cardul.
- Te avertizează când ceasul unui aparat pare greșit cu ore sau zile. O diferență de câteva minute nu se poate detecta.
- Fișierele mici pe care aparatul le face pentru el (`.DAT`, `.THM`, `.LRV`, `.BIM` și altele) sunt numărate, dar nu copiate.

## Ce s-a testat

| | |
|---|---|
| Copiere, verificare, oprire, reluare | Teste automate, plus 120 de NEF-uri reale și 3 filme de pe Nikon Z6 II și D750, comparate cu alt instrument MD5 |
| Carduri reale în cititor | **Încă netestat** |
| Canon, Sony, Fujifilm, DJI | **Încă netestat.** Aparatul nu e recunoscut din fișiere CR3 sau de pe carduri doar cu video: alegi tu folderul |
| Mac și Linux | **Netestat** |

## Alternative

[Ingesto](https://github.com/noar-justedit/ingesto) și [Stow](https://www.lumirastudio.com/stow/) sunt gratuite și făcute pentru echipe video. Alege-le dacă ai nevoie de liste MHL sau rapoarte PDF. Aceasta e făcută pentru fotografi și echipe mici care vor o fereastră simplă și foldere gata făcute.

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues).

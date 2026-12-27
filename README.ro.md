# Wedding Card Ingest

[English](README.md) · **Română**

Copiază toate cardurile de memorie în două locuri deodată, verifică fiecare fișier și le aranjează pe aparate. Apoi îți spune ce carduri poți formata. Rulează pe PC-ul tău și nu încarcă nimic pe internet.

> [!NOTE]
> **Versiune de început (0.1).** La primele evenimente, verifică și tu copiile înainte să formatezi un card.

![Fereastra după trei carduri](images/window.ro.png)

## Folosire

1. Bagă toate cardurile odată sau pe rând.
2. Scrie numele evenimentului și data, apoi alege două foldere de pe **discuri diferite**.
3. Verifică folderul ales pentru fiecare card: `CAM1`, `CAM2`, `RECORDER` sau `DRONE`. Ține minte aparatele după serie.
4. Apasă **Copiază și verifică**.

| Rezultat | Ce înseamnă |
|---|---|
| **Verde** | Toate pozele, filmările și sunetele sunt verificate în ambele locuri. Poți formata cardul. |
| **Galben** | Copiile sunt bune, dar a rămas ceva pe card sau lipsește al doilea disc. Îți spune ce. |
| **Roșu** | Ceva nu a mers. Nu formata. |

Dacă se oprește la jumătate, pornește din nou: continuă de unde a rămas.

## Linie de comandă, fără instalare

Ai nevoie doar de [Python](https://www.python.org/downloads/) 3.11 sau mai nou. Nu se instalează niciun pachet.

```powershell
git clone https://github.com/johhhnny-sins/wedding-card-ingest
cd wedding-card-ingest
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

## Apoi: expunere și temperatură

[Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure) învață din vreo 50 de poze editate de tine și le face pe rest. După copiere primești comenzile cu folderul completat.

## Ce s-a testat

| | |
|---|---|
| Copiere, verificare, oprire, reluare | Teste automate, plus 120 de NEF-uri reale și 3 filme de pe Nikon Z6 II și D750, comparate cu alt instrument MD5 |
| Carduri reale în cititor | **Încă netestat** |
| Canon, Sony, Fujifilm, DJI | **Încă netestat.** Aparatul nu e recunoscut din fișiere CR3 sau de pe carduri doar cu video: alegi tu folderul |
| Mac și Linux | **Netestat** |

## Alternative

[Ingesto](https://github.com/noar-justedit/ingesto) și [Stow](https://www.lumirastudio.com/stow/) sunt gratuite și făcute pentru echipe video. Alege-le dacă ai nevoie de liste MHL sau rapoarte PDF. Aceasta e făcută pentru nunți și botezuri.

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues).

# SD Archive : sauvegarde vérifiée de cartes SD pour photographes et vidéastes

![Une main tient une carte SD devant le titre SD Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

SD Archive est un outil Windows gratuit pour les photographes et les équipes vidéo. Il copie vos cartes SD sur deux disques à la fois, contrôle par MD5 chaque photo, vidéo et fichier son, puis vous indique quelle carte peut être formatée sans risque. Il fonctionne sur votre PC, n’envoie rien en ligne et **ne supprime jamais rien sur une carte**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/T%C3%A9l%C3%A9charger_pour_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Laisser_un_pourboire-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Toujours vérifié** : les deux copies sont relues sur le disque et comparées avec MD5
- **Gratuit, même pour les prestations payées** : deux copies à la fois, sans licence à acheter
- **Fait pour les événements** : il peut ne prendre que le jour J, jusqu’à 06:00, et prévient si l’horloge d’un appareil semble fausse

> [!NOTE]
> **Première version (0.1).** Lors de vos premiers événements, vérifiez aussi les copies vous-même avant de formater une carte.

✅ **Décharge vos cartes**, toutes ensemble ou une par une<br>
✅ **Fait une seconde copie** sur un autre disque en même temps<br>
✅ **Contrôle les deux copies** par MD5, relues depuis le disque<br>
✅ **Range les dossiers** par événement et par boîtier : photos, vidéo, son, drone<br>
✅ **Affiche un résultat clair** pour chaque carte : vert, jaune ou rouge<br>
✅ **Fenêtre ou ligne de commande (CLI)** : le même moteur, avec `--json` pour les scripts

![La fenêtre après trois cartes](images/window.png)

La fenêtre et les messages du programme sont en anglais et en roumain.

![Démonstration: SD Archive](images/demo.gif)

## Ce qui a été testé

| Élément | État |
|---|---|
| Copie, contrôle, arrêt, reprise | Tests automatiques, plus 120 vrais fichiers NEF et 3 vidéos d’un Nikon Z6 II et d’un D750, comparés avec un autre outil MD5 |
| Vraies cartes mémoire dans un lecteur | Testé par l’auteur |
| Canon, Sony, Fujifilm, DJI | **Pas encore testé.** Le boîtier n’est pas reconnu à partir de fichiers CR3 ni sur une carte qui ne contient que de la vidéo : choisissez vous-même le dossier |
| Mac et Linux | **Non testé** |

## Prérequis et dépendances

| Élément | Obligatoire ? | Détails |
|---|---|---|
| Windows 10 ou 11, 64 bits | Oui | Testé sous Windows 11 |
| Lecteur de cartes | Oui | Windows doit afficher la carte comme un lecteur, ou comme un dossier que vous pouvez ajouter |
| Deux disques différents avec assez d’espace libre | Recommandé | Avec une seule copie, le résultat reste jaune |
| Connexion Internet | Pour le téléchargement uniquement | Rien n’est envoyé en ligne |
| [Python](https://www.python.org/downloads/) 3.11 ou plus récent | Pour exécuter le code uniquement | Le ZIP n’en a pas besoin. Aucun paquet Python à installer. |
| PyInstaller | Pour créer le `.exe` uniquement | `build.ps1` l’installe |

## Démarrage rapide

![Quatre étapes : insérer les cartes, choisir deux disques, copier, formater quand c’est vert](images/steps.png)

1. Extrayez tout le ZIP, puis ouvrez `SDArchive.exe`. Il n’est pas signé, Windows peut donc afficher un avertissement.
2. Insérez les cartes. Saisissez le nom et la date de l’événement, puis choisissez deux dossiers sur des **disques différents**.
3. Vérifiez le dossier attribué à chaque carte : `CAM1`, `CAM2`, `RECORDER` ou `DRONE`. Le programme reconnaît ensuite vos boîtiers à leur numéro de série.
4. Cliquez sur **Copy and verify**.

| Résultat | Signification |
|---|---|
| **Vert** | Toutes les photos, vidéos et sons sont vérifiés aux deux endroits. Vous pouvez formater la carte. |
| **Jaune** | Les copies sont bonnes, mais il reste quelque chose sur la carte ou il manque une seconde copie sur un autre disque. Le programme vous dit quoi. |
| **Rouge** | Un problème est survenu. Ne formatez pas. |

En cas d’interruption, relancez-le : il reprend là où il s’était arrêté.

## Dossiers

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

Avec `--lang ro`, ou RO dans la fenêtre, les dossiers portent des noms roumains.

## Ce qui protège vos photos

- Il n’écrit jamais sur une carte, n’y supprime rien et ne la formate jamais.
- Il n’écrase jamais un fichier. Si un autre fichier porte le même nom, le nouveau reçoit son propre dossier ou la carte passe au rouge.
- Après l’écriture, il relit les deux copies **depuis le disque**, et non depuis la mémoire de Windows, puis compare leur MD5 à celui de la carte. Si un disque ne le permet pas, il vous le signale.
- Il vous avertit quand l’horloge d’un boîtier semble décalée de plusieurs heures ou jours. Un écart de quelques minutes ne peut pas être détecté.
- Les petits fichiers que le boîtier crée pour lui-même (`.DAT`, `.THM`, `.LRV`, `.BIM`, etc.) sont comptés, mais pas copiés.

## Ligne de commande

Avec [Python](https://www.python.org/downloads/) 3.11 ou plus récent, il n’y a rien d’autre à installer. Le ZIP pour Windows contient aussi `ingest.exe`, qui accepte les mêmes commandes sans Python : `.\ingest.exe list`.

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # ouvre la fenêtre
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run` affiche le plan sans rien écrire. `--yes` ne demande pas de confirmation. `--json` est destiné aux scripts.
- `--date` prend cette journée jusqu’à 06:00 le lendemain matin. Sans cette option, toute la carte est copiée.
- `verify` contrôle à nouveau un événement, même des mois plus tard, à partir de la liste `_checksums.md5`.
- Codes de sortie : `0` vert, `1` rouge, `2` jaune, `3` rien n’a été fait.

## Avec Claude Code, Codex ou une autre IA en ligne de commande

[`AGENTS.md`](AGENTS.md) (en anglais) explique à l’agent comment copier les cartes sans risque. Codex le lit automatiquement et Claude Code le charge par `CLAUDE.md`. Avec un autre outil, demandez-lui d’abord de lire `AGENTS.md`.

Lancez votre outil dans le dossier `sd-archive`, puis collez :

> Lis AGENTS.md. Mes cartes mémoire sont dans le lecteur. Montre-moi ce qu’elles contiennent, fais une simulation pour l’événement « Ana & Mihai » vers D: et E:, et demande-moi mon accord avant de copier.

## Dans un flux de travail

| Étape | Outil |
|---|---|
| **1. Décharger, sauvegarder, ranger** | **SD Archive** (cet outil) |
| **2. Retoucher environ 50 photos** | Vous, dans Lightroom Classic |
| **3. Exposition et balance des blancs sur le reste** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), gratuit aussi |

Une fois la copie terminée, SD Archive vous donne les commandes de l’étape 3 avec le bon dossier déjà rempli.

## Comparaison avec d’autres outils

| Outil | Prix | Téléchargement pour Windows |
|---|---|---|
| **SD Archive** | **Gratuit** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | Gratuit | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

Vérifié le 30 décembre 2026. SD Archive et Ingesto relisent toujours les copies et les comparent. OffShoot compare par défaut la taille des fichiers ; la vérification complète est un réglage. Ingesto et OffShoot sont conçus pour les équipes vidéo et peuvent aussi créer des rapports MHL.

## Alternatives

[Ingesto](https://github.com/noar-justedit/ingesto) et [Stow](https://www.lumirastudio.com/stow/) sont gratuits et conçus pour les équipes vidéo. Choisissez-les si vous avez besoin de listes MHL ou de rapports PDF. SD Archive s’adresse aux photographes et aux petites équipes qui veulent une fenêtre simple et des dossiers déjà prêts.

## Questions fréquentes

**Supprime-t-il ou formate-t-il mes cartes ?** Non. Il ne fait que les lire. Vous formatez la carte vous-même, dans le boîtier, une fois le résultat au vert.

**Mes photos sont-elles envoyées en ligne ?** Non. Tout reste sur votre PC et vos disques.

**Puis-je l’utiliser avec un seul disque ?** Oui, mais le résultat reste jaune, car une seule copie n’est pas une sauvegarde.

**Mon boîtier n’est pas reconnu. Que faire ?** Sélectionnez la carte et choisissez son dossier, par exemple `CAM1`. La copie et le contrôle fonctionnent de la même façon.

**Ma carte n’apparaît pas dans la liste.** Vérifiez que Windows l’affiche comme un lecteur, ou cliquez sur **Add folder...** et choisissez-la.

**Windows indique qu’il a protégé mon ordinateur.** Le programme n’est pas signé. Vous pouvez d’abord lire le code ici, puis choisir **Informations complémentaires → Exécuter quand même**, ou lancer `py ingest.py`.

## D’autres outils gratuits

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Ouvrez une [issue](../../issues) en indiquant votre boîtier, les types de fichiers présents sur la carte, votre version de Windows et le résultat obtenu. Merci de ne pas publier de photos de clients ni `settings.json`, qui contient les numéros de série de vos boîtiers.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, y compris pour vos propres prestations photo et vidéo rémunérées. Pour le vendre, le proposer comme service ou l’intégrer à un produit commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec les marques d’appareils ou de logiciels citées ici.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/map-memory-card-technology-1189403/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).

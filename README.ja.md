# SD Archive：撮影後の SD カードを 2 か所にバックアップし、照合するツール

![SD Archive のタイトルの前で SD カードを持つ手](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

SD Archive は、フォトグラファーと映像チームのための無料の Windows ツールです。SD カードを 2 台のドライブへ同時にコピーし、写真、動画、音声のすべてを MD5 で照合して、フォーマットしてよいカードを知らせます。処理はお使いの PC 上だけで行われ、何もアップロードしません。**カードの中身を削除することもありません**。

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Windows_%E7%89%88%E3%82%92%E3%83%80%E3%82%A6%E3%83%B3%E3%83%AD%E3%83%BC%E3%83%89_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 版をダウンロード (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%E3%83%81%E3%83%83%E3%83%97%E3%82%92%E9%80%81%E3%82%8B-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **必ず検証**：2 つのコピーをドライブから読み直し、MD5 で照合します
- **無料、有償の撮影でも使える**：ライセンスを買わずに 2 か所へ同時にコピー
- **イベント撮影向け**：当日から翌朝 06:00 までだけをコピーでき、カメラの時計がおかしいと知らせます

> [!NOTE]
> **初期バージョン（0.1）です。** 使い始めのうちは、カードをフォーマットする前にご自身でもコピーを確認してください。

✅ **カードの取り込み**：まとめてでも 1 枚ずつでも<br>
✅ **2 つ目のコピー**を別のドライブへ同時に作成<br>
✅ **両方のコピーを照合**：ドライブから読み直して MD5 を比較<br>
✅ **フォルダーを自動整理**：イベントとカメラごとに、写真、動画、音声、ドローンへ<br>
✅ **カードごとにわかりやすい結果**：緑、黄、赤<br>
✅ **ウィンドウでもコマンドライン（CLI）でも**同じ処理。スクリプト用の `--json` も用意

![カード 3 枚をコピーした後のウィンドウ](images/window.png)

ウィンドウとメッセージの表示言語は、英語とルーマニア語です。

![デモ: SD Archive](images/demo.gif)

## テスト状況

| 項目 | 状況 |
|---|---|
| コピー、照合、停止、再開 | 自動テストに加え、ニコン Z6 II と D750 の実際の NEF 120 枚と動画 3 本を、別の MD5 ツールと比較 |
| カードリーダーに挿した実際のカード | 作者がテスト済み |
| キヤノン、ソニー、富士フイルム、DJI | **未テスト。** CR3 ファイルや動画だけのカードからはカメラを判別できないため、フォルダーを手動で選んでください |
| Mac と Linux | **未テスト** |

## 動作環境と必要なもの

| 項目 | 必須 | 説明 |
|---|---|---|
| Windows 10 または 11（64 ビット） | 必須 | Windows 11 で動作確認済み |
| カードリーダー | 必須 | カードが Windows でドライブ、または追加できるフォルダーとして表示されること |
| 空き容量が十分にある別々のドライブ 2 台 | 推奨 | コピーが 1 つだけの場合、結果は黄色のままです |
| インターネット接続 | ダウンロード時のみ | 何もアップロードしません |
| [Python](https://www.python.org/downloads/) 3.11 以降 | コードから実行する場合のみ | ZIP 版には不要です。追加の Python パッケージもいりません。 |
| PyInstaller | `.exe` を作成する場合のみ | `build.ps1` がインストールします |

## クイックスタート

![4 つの手順：カードを挿す、ドライブを 2 台選ぶ、コピーする、緑になったらフォーマットする](images/steps.png)

1. ZIP をすべて展開し、`SDArchive.exe` を開きます。署名がないため、Windows の警告が表示されることがあります。
2. カードを挿し、イベント名と日付を入力して、**別々のドライブ**にあるフォルダーを 2 つ選びます。
3. カードごとのフォルダー（`CAM1`、`CAM2`、`RECORDER`、`DRONE`）を確認します。カメラはシリアル番号で記憶されます。
4. **Copy and verify** を押します。

| 結果 | 意味 |
|---|---|
| **緑** | すべての写真、動画、音声を両方のコピーで照合しました。カードをフォーマットできます。 |
| **黄** | コピーは正常ですが、カードに残っているファイルがあるか、別のドライブに 2 つ目のコピーがありません。理由も表示されます。 |
| **赤** | 問題が発生しました。フォーマットしないでください。 |

途中で止まった場合は、もう一度始めてください。続きから再開します。

## フォルダー構成

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

`--lang ro` を付けるか、ウィンドウで RO を選ぶと、フォルダー名はルーマニア語になります。

## 写真を守る仕組み

- カードへの書き込み、削除、フォーマットは一切行いません。
- ファイルを上書きしません。同じ名前の別ファイルがある場合は、新しいファイルを専用フォルダーに入れるか、カードを赤にします。
- 書き込み後、Windows のメモリーではなく**ドライブから**両方のコピーを読み直し、カードの MD5 と比較します。ドライブが対応していない場合はお知らせします。
- カメラの時計が数時間から数日ずれていると思われるときは警告します。数分のずれは検出できません。
- カメラが自分用に作る小さなファイル（`.DAT`、`.THM`、`.LRV`、`.BIM` など）は、数えるだけでコピーしません。

## コマンドライン

[Python](https://www.python.org/downloads/) 3.11 以降があれば、ほかに何もインストールする必要はありません。Windows 用 ZIP には `ingest.exe` も入っており、Python なしで同じコマンドを使えます：`.\ingest.exe list`

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # ウィンドウを開く
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run` は計画を表示するだけで、何も書き込みません。`--yes` は確認を省略します。`--json` はスクリプト用です。
- `--date` はその日から翌朝 06:00 までの分をコピーします。省略するとカード全体をコピーします。
- `verify` は `_checksums.md5` の一覧をもとに、イベントを照合し直します。数か月後でも使えます。
- 終了コード：`0` 緑、`1` 赤、`2` 黄、`3` 何も実行されなかった

## Claude Code、Codex などの AI CLI で使う

[`AGENTS.md`](AGENTS.md)（英語）に、AI エージェントがカードを安全にコピーするための手順をまとめています。Codex は自動で読み込み、Claude Code は `CLAUDE.md` 経由で読み込みます。ほかのツールでは、最初に `AGENTS.md` を読むよう指示してください。

`sd-archive` フォルダーでツールを起動し、次の文を貼り付けます。

> AGENTS.md を読んでください。メモリーカードはリーダーに挿してあります。中身を見せてから、イベント「Ana & Mihai」を D: と E: にコピーするドライランを実行してください。コピーする前に必ず確認してください。

## ワークフローの中での役割

| 手順 | ツール |
|---|---|
| **1. 取り込み、バックアップ、整理** | **SD Archive** (このツール) |
| **2. 約 50 枚を編集** | ご自身で、Lightroom Classic を使って |
| **3. 残りの写真の露出とホワイトバランス** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), こちらも無料 |

コピーが終わると、SD Archive が手順 3 のコマンドを、正しいフォルダーを入力した状態で表示します。

## ほかのツールとの比較

| ツール | 価格 | Windows 版のサイズ |
|---|---|---|
| **SD Archive** | **無料** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | 無料 | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

2026 年 12 月 30 日に確認。SD Archive と Ingesto は、必ずコピーを読み直して照合します。OffShoot は初期設定ではファイルサイズだけを比べ、完全な検証は設定で選びます。Ingesto と OffShoot は動画制作チーム向けで、MHL レポートも作成できます。

## ほかの選択肢

[Ingesto](https://github.com/noar-justedit/ingesto) と [Stow](https://www.lumirastudio.com/stow/) は、映像チーム向けの無料ツールです。MHL リストや PDF レポートが必要な場合はそちらが向いています。SD Archive は、シンプルなウィンドウと整理済みのフォルダーを求めるフォトグラファーや小さなチームのために作りました。

## よくある質問

**カードの中身を削除したり、フォーマットしたりしますか？** いいえ。読み取るだけです。緑になったのを確認してから、ご自身でカメラを使ってフォーマットしてください。

**写真はアップロードされますか？** いいえ。すべてお使いの PC とドライブの中に残ります。

**ドライブが 1 台だけでも使えますか？** はい。ただし、コピーが 1 つだけではバックアップにならないため、結果は黄色のままです。

**カメラが認識されません。** カードを選択し、`CAM1` などのフォルダーを指定してください。コピーと照合は同じように行われます。

**カードが一覧に出てきません。** Windows でドライブとして表示されているか確認するか、**Add folder...** を押して選んでください。

**「Windows によって PC が保護されました」と表示されます。** プログラムに署名がないためです。ここでコードを確認してから **詳細情報 → 実行** を選ぶか、`py ingest.py` を実行してください。

## その他の無料ツール

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

カメラの機種、カード内のファイル形式、Windows のバージョン、表示された結果を [issue](../../issues) でお知らせください。お客様の写真や、カメラのシリアル番号が含まれる `settings.json` は投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。ご自身が有償で請け負う写真や動画の仕事も含め、無料で使えます。販売、サービスとしての提供、商用製品への組み込みを希望する場合は、事前に [issue](../../issues) でお問い合わせください。本プロジェクトは独立したもので、ここに挙げたカメラやソフトウェアのブランドとは関係ありません。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/map-memory-card-technology-1189403/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。

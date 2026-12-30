# SD Archive: 사진·영상 촬영 후 SD 카드 백업 및 검증 도구

![SD Archive 제목 앞에서 SD 카드를 든 손](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

SD Archive는 사진가와 영상 팀을 위한 무료 Windows 도구입니다. SD 카드를 드라이브 두 개에 동시에 복사하고, 모든 사진과 영상, 소리 파일을 MD5로 검증한 다음 어떤 카드를 포맷해도 되는지 알려 줍니다. 내 PC에서만 실행되고 아무것도 업로드하지 않으며, **카드에서 어떤 파일도 삭제하지 않습니다**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/Windows%EC%9A%A9_%EB%8B%A4%EC%9A%B4%EB%A1%9C%EB%93%9C_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows용 다운로드 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%ED%8C%81_%EB%B3%B4%EB%82%B4%EA%B8%B0-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **항상 검증**: 두 복사본을 드라이브에서 다시 읽어 MD5로 비교합니다
- **무료, 유료 촬영에도 사용 가능**: 라이선스 구매 없이 두 곳에 동시에 복사
- **행사 촬영용**: 행사 당일부터 다음 날 06:00까지만 복사할 수 있고, 카메라 시계가 이상하면 알려 줍니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 처음 몇 번은 카드를 포맷하기 전에 사본을 직접 확인하세요.

✅ **카드 가져오기**: 한꺼번에 또는 한 장씩<br>
✅ **두 번째 사본**을 다른 드라이브에 동시에 저장<br>
✅ **두 사본 모두 검증**: 드라이브에서 다시 읽어 MD5 비교<br>
✅ **폴더 정리**: 행사와 카메라별로 사진, 영상, 소리, 드론 구분<br>
✅ **카드마다 분명한 결과**: 초록, 노랑, 빨강<br>
✅ **창 또는 명령줄(CLI)**: 같은 엔진, 스크립트용 `--json` 지원

![카드 세 장을 복사한 뒤의 창](images/window.png)

프로그램 창과 메시지는 영어와 루마니아어로 제공됩니다.

![데모: SD Archive](images/demo.gif)

## 테스트 현황

| 항목 | 상태 |
|---|---|
| 복사, 검증, 중지, 이어서 하기 | 자동 테스트와 함께 니콘 Z6 II와 D750의 실제 NEF 파일 120개, 영상 3개를 다른 MD5 도구와 비교 |
| 리더기에 꽂은 실제 메모리 카드 | 제작자가 테스트함 |
| 캐논, 소니, 후지필름, DJI | **아직 테스트하지 않음.** CR3 파일이나 영상만 있는 카드로는 카메라를 인식하지 못하므로 폴더를 직접 선택하세요 |
| Mac과 Linux | **테스트하지 않음** |

## 요구 사항 및 의존성

| 항목 | 필수 여부 | 설명 |
|---|---|---|
| Windows 10 또는 11(64비트) | 필수 | Windows 11에서 테스트 |
| 카드 리더기 | 필수 | 카드가 Windows에서 드라이브나 추가할 수 있는 폴더로 보여야 합니다 |
| 여유 공간이 충분한 서로 다른 드라이브 두 개 | 권장 | 사본이 하나뿐이면 결과가 노란색으로 남습니다 |
| 인터넷 연결 | 내려받을 때만 | 아무것도 업로드하지 않습니다 |
| [Python](https://www.python.org/downloads/) 3.11 이상 | 코드를 직접 실행할 때만 | ZIP에는 필요 없습니다. 설치할 Python 패키지도 없습니다. |
| PyInstaller | `.exe`를 만들 때만 | `build.ps1`이 설치합니다 |

## 빠른 시작

![네 단계: 카드 꽂기, 드라이브 두 개 선택, 복사, 초록색이면 포맷](images/steps.png)

1. ZIP 전체의 압축을 풀고 `SDArchive.exe`를 엽니다. 서명되지 않은 프로그램이라 Windows 경고가 나올 수 있습니다.
2. 카드를 꽂고 행사 이름과 날짜를 적은 뒤, **서로 다른 드라이브**에 있는 폴더 두 개를 선택합니다.
3. 카드마다 지정된 폴더(`CAM1`, `CAM2`, `RECORDER`, `DRONE`)를 확인합니다. 카메라는 일련번호로 기억합니다.
4. **Copy and verify**를 누릅니다.

| 결과 | 의미 |
|---|---|
| **초록** | 모든 사진, 영상, 소리 파일이 두 곳에서 검증되었습니다. 카드를 포맷해도 됩니다. |
| **노랑** | 사본은 정상이지만 카드에 남은 파일이 있거나 다른 드라이브에 두 번째 사본이 없습니다. 이유를 알려 줍니다. |
| **빨강** | 문제가 생겼습니다. 포맷하지 마세요. |

도중에 멈추면 다시 시작하세요. 멈춘 곳부터 이어집니다.

## 폴더 구조

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

`--lang ro`를 쓰거나 창에서 RO를 선택하면 폴더 이름이 루마니아어로 만들어집니다.

## 사진을 지키는 방법

- 카드에 쓰거나 카드의 파일을 지우거나 카드를 포맷하는 일이 전혀 없습니다.
- 파일을 덮어쓰지 않습니다. 이름이 같은 다른 파일이 있으면 새 파일을 별도 폴더에 넣거나 카드를 빨간색으로 표시합니다.
- 쓰기가 끝나면 Windows 메모리가 아니라 **드라이브에서** 두 사본을 다시 읽어 카드의 MD5와 비교합니다. 드라이브가 이를 지원하지 않으면 알려 줍니다.
- 카메라 시계가 몇 시간이나 며칠씩 틀린 것 같으면 경고합니다. 몇 분 차이는 찾아낼 수 없습니다.
- 카메라가 스스로 만드는 작은 파일(`.DAT`, `.THM`, `.LRV`, `.BIM` 등)은 개수만 세고 복사하지 않습니다.

## 명령줄

[Python](https://www.python.org/downloads/) 3.11 이상만 있으면 더 설치할 것이 없습니다. Windows용 ZIP에는 `ingest.exe`도 들어 있어 Python 없이 같은 명령을 쓸 수 있습니다: `.\ingest.exe list`

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # 창 열기
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run`은 계획만 보여 주고 아무것도 쓰지 않습니다. `--yes`는 확인을 생략합니다. `--json`은 스크립트용입니다.
- `--date`는 그날부터 다음 날 아침 06:00까지의 파일을 복사합니다. 생략하면 카드 전체를 복사합니다.
- `verify`는 `_checksums.md5` 목록으로 행사를 다시 검증합니다. 몇 달 뒤에도 쓸 수 있습니다.
- 종료 코드: `0` 초록, `1` 빨강, `2` 노랑, `3` 실행된 작업 없음

## Claude Code, Codex 등 AI CLI와 함께 사용하기

[`AGENTS.md`](AGENTS.md)(영문)에는 AI 에이전트가 카드를 안전하게 복사하는 방법이 적혀 있습니다. Codex는 이 파일을 자동으로 읽고, Claude Code는 `CLAUDE.md`를 통해 읽습니다. 다른 도구에서는 먼저 `AGENTS.md`를 읽으라고 요청하세요.

`sd-archive` 폴더에서 도구를 실행한 뒤 다음을 붙여 넣으세요.

> AGENTS.md를 읽어 줘. 메모리 카드는 리더기에 꽂혀 있어. 카드에 무엇이 있는지 보여 주고, “Ana & Mihai” 행사를 D:와 E:에 복사하는 모의 실행을 한 다음, 실제로 복사하기 전에 나에게 물어봐.

## 작업 흐름에서의 위치

| 단계 | 도구 |
|---|---|
| **1. 가져오기, 백업, 정리** | **SD Archive** (이 도구) |
| **2. 약 50장 보정** | Lightroom Classic에서 직접 |
| **3. 나머지 사진의 노출과 화이트 밸런스** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), 역시 무료 |

복사가 끝나면 SD Archive가 올바른 폴더를 채운 3단계 명령을 보여 줍니다.

## 다른 도구와 비교

| 도구 | 가격 | Windows용 다운로드 |
|---|---|---|
| **SD Archive** | **무료** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | 무료 | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

2026년 12월 30일에 확인했습니다. SD Archive와 Ingesto는 항상 복사본을 다시 읽어 비교합니다. OffShoot는 기본적으로 파일 크기만 비교하며, 전체 검증은 설정에서 고릅니다. Ingesto와 OffShoot는 영상 팀을 위한 도구이며 MHL 보고서도 만들 수 있습니다.

## 다른 선택지

[Ingesto](https://github.com/noar-justedit/ingesto)와 [Stow](https://www.lumirastudio.com/stow/)는 영상 팀을 위해 만들어진 무료 도구입니다. MHL 목록이나 PDF 보고서가 필요하다면 이 도구들을 선택하세요. SD Archive는 단순한 창과 미리 정리된 폴더를 원하는 사진가와 소규모 팀을 위해 만들었습니다.

## 자주 묻는 질문

**카드를 지우거나 포맷하나요?** 아니요. 읽기만 합니다. 초록색을 확인한 뒤 카메라에서 직접 포맷하세요.

**사진이 업로드되나요?** 아니요. 모든 파일은 내 PC와 드라이브에만 남습니다.

**드라이브가 하나뿐이어도 되나요?** 네. 다만 사본 하나만으로는 백업이라고 할 수 없어 결과가 노란색으로 남습니다.

**카메라를 인식하지 못합니다. 어떻게 하나요?** 카드를 선택하고 `CAM1` 같은 폴더를 지정하세요. 복사와 검증은 똑같이 진행됩니다.

**카드가 목록에 보이지 않습니다.** Windows에서 드라이브로 보이는지 확인하거나 **Add folder...**를 눌러 직접 선택하세요.

**Windows에서 PC를 보호했다는 메시지가 나옵니다.** 서명되지 않은 프로그램이기 때문입니다. 여기서 코드를 먼저 확인한 뒤 **추가 정보 → 실행**을 선택하거나 `py ingest.py`를 실행하세요.

## 다른 무료 도구

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

카메라 모델, 카드에 있는 파일 형식, Windows 버전, 표시된 결과를 [issue](../../issues)로 알려 주세요. 고객 사진이나 카메라 일련번호가 들어 있는 `settings.json`은 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 직접 맡은 유료 사진·영상 작업을 포함해 무료로 쓸 수 있습니다. 판매하거나 서비스로 제공하거나 상용 제품에 넣으려면 먼저 [issue](../../issues)로 문의하세요. 독립 프로젝트이며 여기에 언급된 카메라 및 소프트웨어 브랜드와 관련이 없습니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/map-memory-card-technology-1189403/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.

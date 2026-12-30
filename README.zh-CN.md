# SD Archive：摄影与视频拍摄后的 SD 卡备份与校验工具

![一只手拿着 SD 卡，背后是 SD Archive 标题](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

SD Archive 是一款面向摄影师和视频团队的免费 Windows 工具。它把 SD 卡同时复制到两块硬盘，用 MD5 校验每一张照片、每一段视频和每一个音频文件，并告诉你哪张卡可以放心格式化。它在你自己的电脑上运行，不上传任何内容，也**绝不删除卡上的任何文件**。

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD_Windows_%E7%89%88_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="下载 Windows 版 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%E6%89%93%E8%B5%8F%E6%94%AF%E6%8C%81-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **始终校验**：两份副本都会从硬盘读回，并用 MD5 比对
- **免费，付费拍摄也可用**：同时制作两份副本，无需购买许可
- **专为活动拍摄设计**：可只复制活动当天到次日 06:00 的文件，并在相机时钟异常时提醒你

> [!NOTE]
> **早期版本（0.1）。** 最初几次使用时，请先自己检查副本，再格式化存储卡。

✅ **导出存储卡**，可一次全部导出，也可逐张进行<br>
✅ **同时制作第二份副本**，存到另一块硬盘<br>
✅ **校验两份副本**：从硬盘重新读取并比对 MD5<br>
✅ **按活动和相机整理文件夹**：照片、视频、录音、无人机<br>
✅ **每张卡都有明确结果**：绿色、黄色或红色<br>
✅ **窗口或命令行（CLI）**：功能相同，`--json` 可供脚本使用

![复制三张卡后的窗口](images/window.png)

程序窗口和提示信息提供英语和罗马尼亚语。

![演示: SD Archive](images/demo.gif)

## 测试情况

| 项目 | 状态 |
|---|---|
| 复制、校验、停止、继续 | 自动测试，另用尼康 Z6 II 和 D750 的 120 个真实 NEF 文件和 3 段视频，与另一款 MD5 工具比对 |
| 读卡器中的真实存储卡 | 作者已测试 |
| 佳能、索尼、富士、大疆 | **尚未测试。** 无法通过 CR3 文件或只有视频的卡识别相机，请自行选择文件夹 |
| Mac 和 Linux | **未测试** |

## 环境要求与依赖

| 项目 | 是否必需 | 说明 |
|---|---|---|
| Windows 10 或 11（64 位） | 必需 | 已在 Windows 11 上测试 |
| 读卡器 | 必需 | 存储卡需在 Windows 中显示为驱动器，或显示为可以添加的文件夹 |
| 两块空间充足的不同硬盘 | 建议 | 只有一份副本时，结果会保持黄色 |
| 网络连接 | 仅下载时需要 | 不会上传任何内容 |
| [Python](https://www.python.org/downloads/) 3.11 或更高版本 | 仅运行源代码时需要 | 使用 ZIP 时不需要，也无需安装任何 Python 包 |
| PyInstaller | 仅生成 `.exe` 时需要 | 由 `build.ps1` 安装 |

## 快速开始

![四个步骤：插入存储卡、选择两块硬盘、复制、变绿后格式化](images/steps.png)

1. 解压整个 ZIP，然后打开 `SDArchive.exe`。程序没有数字签名，Windows 可能会弹出警告。
2. 插入存储卡，填写活动名称和日期，再选择位于**不同硬盘**上的两个文件夹。
3. 检查每张卡对应的文件夹：`CAM1`、`CAM2`、`RECORDER` 或 `DRONE`。程序会按序列号记住你的相机。
4. 点击 **Copy and verify**。

| 结果 | 含义 |
|---|---|
| **绿色** | 所有照片、视频和音频在两处均已校验，可以格式化这张卡。 |
| **黄色** | 副本没有问题，但卡上还有未复制的内容，或缺少另一块硬盘上的第二份副本。程序会说明原因。 |
| **红色** | 出现错误，请勿格式化。 |

如果中途停止，重新启动即可，程序会从停下的地方继续。

## 文件夹结构

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

使用 `--lang ro`，或在窗口中选择 RO 时，文件夹名称为罗马尼亚语。

## 如何保护你的照片

- 绝不向存储卡写入，不删除卡上的内容，也不格式化。
- 绝不覆盖文件。遇到同名的不同文件时，新文件会放进单独的文件夹，或将该卡标为红色。
- 写入后，会**从硬盘**而不是 Windows 内存重新读取两份副本，并与卡上文件比对 MD5。如果硬盘不支持这种读取方式，程序会告诉你。
- 相机时钟看起来相差数小时或数天时会提醒你；几分钟的误差无法检测。
- 相机自己生成的小文件（`.DAT`、`.THM`、`.LRV`、`.BIM` 等）只计数，不复制。

## 命令行

只要有 [Python](https://www.python.org/downloads/) 3.11 或更高版本，就不必再安装其他东西。Windows 版 ZIP 中还有 `ingest.exe`，无需 Python 即可使用相同命令：`.\ingest.exe list`。

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # 打开窗口
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

- `--dry-run` 只显示计划，不写入任何内容。`--yes` 不再询问。`--json` 供脚本使用。
- `--date` 复制当天到次日早上 06:00 的文件；不加则复制整张卡。
- `verify` 根据 `_checksums.md5` 列表重新校验某个活动，几个月后也可以。
- 退出代码：`0` 绿色，`1` 红色，`2` 黄色，`3` 未执行任何操作。

## 搭配 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md)（英文）写明了 AI 代理如何安全地复制存储卡。Codex 会自动读取，Claude Code 通过 `CLAUDE.md` 读取；使用其他工具时，请先让它阅读 `AGENTS.md`。

在 `sd-archive` 文件夹中启动你的工具，然后粘贴：

> 请阅读 AGENTS.md。存储卡已插入读卡器。先告诉我卡里有什么，再为活动“Ana & Mihai”模拟复制到 D: 和 E:，正式复制之前先问我。

## 工作流程中的一环

| 步骤 | 工具 |
|---|---|
| **1. 导出、备份、整理** | **SD Archive** (本工具) |
| **2. 修大约 50 张照片** | 你自己，在 Lightroom Classic 中 |
| **3. 其余照片的曝光和白平衡** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), 同样免费 |

复制完成后，SD Archive 会给出第 3 步的命令，并已填好正确的文件夹。

## 与其他工具对比

| 工具 | 价格 | Windows 版下载大小 |
|---|---|---|
| **SD Archive** | **免费** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | 免费 | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

核对日期：2026 年 12 月 30 日。SD Archive 和 Ingesto 始终会读回副本并进行比对。OffShoot 默认只比较文件大小，完整校验需要在设置中选择。Ingesto 和 OffShoot 面向视频团队，还能生成 MHL 报告。

## 其他选择

[Ingesto](https://github.com/noar-justedit/ingesto) 和 [Stow](https://www.lumirastudio.com/stow/) 都是免费的，专为视频团队设计。如果你需要 MHL 列表或 PDF 报告，请选择它们。SD Archive 适合想要简单窗口和现成文件夹结构的摄影师和小团队。

## 常见问题

**会删除或格式化我的存储卡吗？** 不会，它只读取存储卡。看到绿色后，由你自己在相机中格式化。

**会上传我的照片吗？** 不会，所有内容都留在你的电脑和硬盘上。

**只有一块硬盘能用吗？** 可以，但结果会保持黄色，因为只有一份副本不算备份。

**无法识别我的相机，怎么办？** 选中这张卡，再为它选择文件夹，例如 `CAM1`。复制和校验的过程完全一样。

**列表中没有我的卡。** 请确认 Windows 将它显示为驱动器，或点击 **Add folder...** 手动选择。

**Windows 提示“已保护你的电脑”。** 程序没有数字签名。你可以先在这里查看代码，再选择**更多信息 → 仍要运行**，或者直接运行 `py ingest.py`。

## 更多免费工具

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请提交 [issue](../../issues)，写明相机型号、卡上的文件类型、Windows 版本和得到的结果。请不要发布客户的照片，也不要发布 `settings.json`，其中包含你相机的序列号。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。可免费使用，包括用于你自己的收费摄影和视频工作。如果要出售、作为服务提供或集成到商业产品中，请先通过 [issue](../../issues) 联系。本项目为独立项目，与文中提到的相机和软件品牌无关。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/map-memory-card-technology-1189403/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。

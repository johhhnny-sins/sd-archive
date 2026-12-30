<div dir="rtl">

# نسخ بطاقات SD احتياطيًا والتحقق منها بعد جلسات التصوير: أداة SD Archive

![يد تمسك بطاقة SD أمام عنوان SD Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

أداة SD Archive برنامج مجاني لنظام Windows موجّه إلى المصورين وفرق الفيديو. تنسخ بطاقات SD إلى قرصين في الوقت نفسه، وتتحقق بواسطة MD5 من كل صورة وفيديو وملف صوتي، ثم تخبرك بالبطاقة التي يمكنك تهيئتها بأمان. تعمل على حاسوبك، ولا ترفع أي شيء إلى الإنترنت، **ولا تحذف أبدًا أي شيء من البطاقة**.

<p align="center">
<a href="../../releases/latest/download/SDArchive.zip"><img src="https://img.shields.io/badge/%D8%AA%D9%86%D8%B2%D9%8A%D9%84_%D9%84%D9%86%D8%B8%D8%A7%D9%85_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="تنزيل لنظام Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%D8%A7%D8%AA%D8%B1%D9%83_%D8%A5%D9%83%D8%B1%D8%A7%D9%85%D9%8A%D8%A9-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **تحقق دائم**: تُقرأ النسختان من القرص مجددًا وتُقارنان عبر MD5
- **مجانية حتى للتصوير المدفوع**: نسختان في وقت واحد دون شراء ترخيص
- **مصممة للمناسبات**: يمكنها نسخ يوم المناسبة فقط حتى 06:00، وتنبّهك إذا بدت ساعة الكاميرا خاطئة

> **إصدار مبكر (0.1).** في المرات الأولى، افحص النسخ بنفسك أيضًا قبل تهيئة أي بطاقة.

✅ **تفرّغ بطاقاتك** دفعة واحدة أو واحدة تلو الأخرى<br>
✅ **تُنشئ نسخة ثانية** على قرص آخر في الوقت نفسه<br>
✅ **تتحقق من النسختين** بقراءتهما مجددًا من القرص ومقارنة MD5<br>
✅ **ترتّب المجلدات** حسب المناسبة والكاميرا: صور وفيديو وصوت ودرون<br>
✅ **تعرض نتيجة واضحة** لكل بطاقة: أخضر أو أصفر أو أحمر<br>
✅ **نافذة أو سطر أوامر (CLI)**: المحرّك نفسه، مع `--json` للسكربتات

![النافذة بعد نسخ ثلاث بطاقات](images/window.png)

نافذة البرنامج ورسائله متاحة بالإنجليزية والرومانية.

![عرض توضيحي: SD Archive](images/demo.gif)

## ما الذي تم اختباره

| العنصر | الحالة |
|---|---|
| النسخ والتحقق والإيقاف والمتابعة | اختبارات آلية، إضافة إلى 120 ملف NEF حقيقيًا و3 مقاطع فيديو من Nikon Z6 II وD750، قورنت بأداة MD5 أخرى |
| بطاقات حقيقية في قارئ البطاقات | اختبرها المطوّر |
| Canon وSony وFujifilm وDJI | **لم تُختبر بعد.** لا يمكن التعرّف على الكاميرا من ملفات CR3 أو من بطاقات تحتوي على فيديو فقط، فاختر المجلد بنفسك |
| Mac وLinux | **لم يُختبر** |

## المتطلبات والاعتماديات

| المطلوب | ضروري؟ | التفاصيل |
|---|---|---|
| Windows 10 أو 11 بنظام 64 بت | نعم | اختُبرت على Windows 11 |
| قارئ بطاقات | نعم | يجب أن تظهر البطاقة في Windows كمحرك أقراص أو كمجلد يمكنك إضافته |
| قرصان مختلفان بمساحة كافية | يُنصح به | مع نسخة واحدة فقط تبقى النتيجة صفراء |
| اتصال بالإنترنت | للتنزيل فقط | لا يُرفع أي شيء |
| [Python](https://www.python.org/downloads/) 3.11 أو أحدث | لتشغيل الكود فقط | لا يحتاج إليه ملف ZIP، ولا توجد حزم Python لتثبيتها. |
| PyInstaller | لإنشاء ملف `.exe` فقط | يثبّته `build.ps1` |

## البدء السريع

![أربع خطوات: أدخل البطاقات، اختر قرصين، انسخ، ثم هيّئ البطاقة عند ظهور الأخضر](images/steps.png)

1. فك ضغط ملف ZIP كاملًا، ثم افتح `SDArchive.exe`. البرنامج غير موقّع رقميًا، لذلك قد يعرض Windows تحذيرًا.
2. أدخل البطاقات، واكتب اسم المناسبة وتاريخها، ثم اختر مجلدين على **قرصين مختلفين**.
3. راجع المجلد المحدد لكل بطاقة: `CAM1` أو `CAM2` أو `RECORDER` أو `DRONE`. يتذكّر البرنامج كاميراتك من أرقامها التسلسلية.
4. اضغط **Copy and verify**.

| النتيجة | المعنى |
|---|---|
| **أخضر** | تم التحقق من كل الصور والفيديوهات والملفات الصوتية في المكانين. يمكنك تهيئة البطاقة. |
| **أصفر** | النسخ سليمة، لكن بقي شيء على البطاقة أو لا توجد نسخة ثانية على قرص آخر. يخبرك البرنامج بالسبب. |
| **أحمر** | حدث خطأ. لا تهيّئ البطاقة. |

إذا توقّف في المنتصف فشغّله من جديد، وسيتابع من حيث توقف.

## المجلدات

<div dir="ltr">

```
Ana & Mihai/
  PHOTO_RAW/CAM1/111NZ6_2/   PHOTO_RAW/CAM2/   PHOTO_DNG/
  VIDEO/CAM1/                VIDEO/RECORDER/   DRONE/
  FINAL/BESTOF, EDITED, REELS                  ALBUM/
```

</div>

عند استخدام `--lang ro` أو اختيار RO في النافذة تكون أسماء المجلدات بالرومانية.

## كيف تبقى صورك آمنة

- لا يكتب على البطاقة أبدًا، ولا يحذف منها شيئًا، ولا يهيّئها.
- لا يستبدل أي ملف. إذا وُجد ملف آخر بالاسم نفسه، يوضع الجديد في مجلد خاص به أو تصبح نتيجة البطاقة حمراء.
- بعد الكتابة يعيد قراءة النسختين **من القرص** لا من ذاكرة Windows، ويقارن MD5 بالبطاقة. وإذا كان القرص لا يسمح بذلك فإنه يخبرك.
- ينبّهك عندما تبدو ساعة إحدى الكاميرات خاطئة بساعات أو أيام. أما فرق بضع دقائق فلا يمكن اكتشافه.
- الملفات الصغيرة التي تنشئها الكاميرا لنفسها (`.DAT` و`.THM` و`.LRV` و`.BIM` وما شابه) تُحصى ولا تُنسخ.

## سطر الأوامر

إذا كان لديك [Python](https://www.python.org/downloads/) 3.11 أو أحدث فلا حاجة إلى تثبيت أي شيء آخر. يحتوي ملف ZIP الخاص بنظام Windows أيضًا على `ingest.exe`، وهو يقبل الأوامر نفسها من دون Python: `.\ingest.exe list`

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/sd-archive
cd sd-archive
py ingest.py                 # opens the window
py ingest.py list
py ingest.py copy --all --event "Ana & Mihai" --date 2026-06-14 --to D:\Weddings --backup E:\Backup --dry-run
py ingest.py copy --card F:=CAM1 --card H:=CAM2 --event "Ana & Mihai" --to D:\Weddings --backup E:\Backup
py ingest.py verify "D:\Weddings\Ana & Mihai"
```

</div>

- يعرض `--dry-run` الخطة ولا يكتب شيئًا. لا يطلب `--yes` التأكيد. أما `--json` فمخصص للسكربتات.
- يأخذ `--date` ملفات ذلك اليوم حتى الساعة 06:00 من صباح اليوم التالي. ومن دونه تُنسخ البطاقة كلها.
- يتحقق `verify` من المناسبة مرة أخرى، حتى بعد أشهر، اعتمادًا على القائمة `_checksums.md5`.
- رموز الخروج: `0` أخضر، `1` أحمر، `2` أصفر، `3` لم يُنفَّذ شيء.

## الاستخدام مع Claude Code أو Codex أو أي أداة ذكاء اصطناعي أخرى في الطرفية

يشرح ملف [`AGENTS.md`](AGENTS.md) (بالإنجليزية) للوكيل كيف ينسخ البطاقات بأمان. يقرؤه Codex تلقائيًا، ويقرؤه Claude Code من خلال `CLAUDE.md`. أما مع الأدوات الأخرى فاطلب منها قراءة `AGENTS.md` أولًا.

شغّل أداتك داخل المجلد `sd-archive`، ثم الصق ما يلي:

> اقرأ AGENTS.md. بطاقات الذاكرة موجودة في القارئ. اعرض عليّ محتواها، ثم نفّذ تشغيلًا تجريبيًا لمناسبة “Ana & Mihai” إلى القرصين D وE، واسألني قبل النسخ.

## جزء من سير العمل

| الخطوة | الأداة |
|---|---|
| **1. التفريغ والنسخ الاحتياطي والترتيب** | **SD Archive** (هذه الأداة) |
| **2. تعديل نحو 50 صورة** | أنت، في Lightroom Classic |
| **3. التعريض وتوازن اللون الأبيض لبقية الصور** | [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure), مجانية أيضًا |

بعد انتهاء النسخ يعطيك SD Archive أوامر الخطوة 3 وقد وُضع فيها المجلد الصحيح.

## مقارنة بأدوات أخرى

| الأداة | السعر | حجم التنزيل لنظام Windows |
|---|---|---|
| **SD Archive** | **مجاني** | **17 MB** |
| [Ingesto 2.20.1](https://github.com/noar-justedit/ingesto) | مجاني | 125 MB |
| [OffShoot](https://hedge.co/products/offshoot) | $169 | – |
| OffShoot Pro | $249 | – |

جرى التحقق في 30 ديسمبر 2026. تعيد SD Archive وIngesto دائمًا قراءة النسخ ومقارنتها. تقارن OffShoot افتراضيًا أحجام الملفات فقط، والتحقق الكامل خيار في الإعدادات. صُممت Ingesto وOffShoot لفرق الفيديو، ويمكنهما أيضًا إنشاء تقارير MHL.

## البدائل

[Ingesto](https://github.com/noar-justedit/ingesto) و[Stow](https://www.lumirastudio.com/stow/) أداتان مجانيتان مصمّمتان لفرق الفيديو. اخترهما إذا كنت تحتاج إلى قوائم MHL أو تقارير PDF. أما SD Archive فهو للمصورين والفرق الصغيرة التي تريد نافذة بسيطة ومجلدات جاهزة.

## الأسئلة الشائعة

**هل يحذف محتوى بطاقاتي أو يهيّئها؟** لا، يقرؤها فقط. أنت من يهيّئ البطاقة داخل الكاميرا بعد ظهور اللون الأخضر.

**هل تُرفع صوري إلى الإنترنت؟** لا. يبقى كل شيء على حاسوبك وأقراصك.

**هل يمكنني استخدامه بقرص واحد؟** نعم، لكن النتيجة تبقى صفراء لأن نسخة واحدة لا تُعد نسخًا احتياطيًا.

**لم يتعرّف على كاميرتي، ماذا أفعل؟** حدّد البطاقة واختر مجلدها، مثل `CAM1`. يتم النسخ والتحقق بالطريقة نفسها.

**بطاقتي لا تظهر في القائمة.** تأكد من أن Windows يعرضها كمحرك أقراص، أو اضغط **Add folder...** واخترها.

**يقول Windows إنه حمى حاسوبي.** البرنامج غير موقّع رقميًا. يمكنك قراءة الكود هنا أولًا، ثم اختيار **More info ← Run anyway**، أو تشغيل `py ingest.py`.

## المزيد من الأدوات المجانية

- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

افتح [issue](../../issues) واذكر طراز الكاميرا وأنواع الملفات على البطاقة وإصدار Windows والنتيجة التي ظهرت. من فضلك لا تنشر صور العملاء ولا ملف `settings.json` لأنه يحتوي على الأرقام التسلسلية لكاميراتك.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني، حتى في أعمال التصوير والفيديو المدفوعة التي تنفّذها بنفسك. إذا أردت بيعه أو تقديمه كخدمة أو دمجه في منتج تجاري، فاسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بعلامات الكاميرات أو البرامج المذكورة هنا.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/map-memory-card-technology-1189403/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>

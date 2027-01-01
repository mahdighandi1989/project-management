# دفتر کار (Work Log) — ثبتِ جزئیِ همهٔ کارها

ثبتِ پیوستهٔ هر یافته، تصمیم، تغییر، راستی‌آزمایی و بازگشت در project-management (الگو: `docs/WORKLOG.md` در Detective-1
و `docs/AUDIT_LOG.md` در ALLIN1). **جدیدترین ورودی در انتهای فایل است.** هر کس (Claude یا هر هوش مصنوعی/انسانِ دیگر)
پس از **هر کار** یک بخش به انتها اضافه می‌کند — هیچ ورودیِ قبلی پاک یا بازنویسی نمی‌شود؛ اصلاح = ورودیِ تازه با برچسب
`[REVERT]` یا `[CORRECTION]`.

**قالبِ هر سطر:** `- **[نوع]** شرح — دلیل/مدرک (فایل، کامیت، خروجیِ تست)`
**انواع:** `[FINDING]` یافته · `[DECISION]` تصمیم · `[CHANGE]` تغییرِ کد/پیکربندی · `[VERIFY]` راستی‌آزمایی ·
`[REVERT]` بازگشت · `[CORRECTION]` اصلاحِ ثبتِ قبلی · `[OWNER]` دستور/درخواستِ مالک · `[TODO]` کارِ باز · `[BLOCKED]` مسدود

**امضا الزامی است:** آخرین خطِ هر بخش —
`> **امضا:** \`<agent-id>\` · YYYY-MM-DD · <یک خط: چطور راستی‌آزمایی شد>` (جزئیات: `AGENTS.md` §4).
`scripts/docs_gate.py` اگر **جدیدترین** بخش امضا نداشته باشد ارسال را رد می‌کند.

هر بخش با `## تاریخ (شماره) — عنوان` شروع می‌شود و در صورتِ وجود، کامیت را ذکر می‌کند.

---

## 2026-10-08 (۱) — «نظارت و سرکشی» و ناظرِ خودکار، به الگوی Detective-1 و ALLIN1

- **[OWNER]** مالک خواست سامانهٔ «نظارت و سرکشی» دو پروژهٔ Detective-1 و ALLIN1 (بدونِ هیچ تغییری در آن دو) کامل و
  دقیق روی این پروژه پیاده شود: شناختن و ثبتِ همهٔ صفحه‌ها و زیرصفحه‌ها با مختصات (چه الان، چه بعداً)، گزینهٔ فوری و
  روتینِ فوری مثلِ Detective-1، آپلودِ هر نوع فایل، بخشِ «درخواستِ عمومی» مثلِ ALLIN1، تغییرِ رنگِ گزارش‌ها با وضعیت و
  بایگانیِ تأییدشده‌ها در دورِ بعد، ثبتِ تازه ذیلِ هر گزارش با فایلِ همان ثبت، انتخابِ «گزارشِ جدید / ذیلِ گزارشِ باز»
  هنگامِ اسکرین، الگوگیری از زمان‌بندی و محلِ بایگانیِ پرامپت‌های روتین‌ها؛ و فایل‌ها به‌جای بک‌اند در پوشهٔ پروژه در
  گوگل درایو با رفرنس و لینکِ مشخص ذخیره شوند و «در بک‌اند چیزی نگه داشته نشود».
- **[FINDING]** روتین‌های دو پروژهٔ مرجع: دورِ کامل دو بار در هفته + صفِ فوری هر ۳ ساعت با دقیقهٔ جدا، هر اجرا نشستِ
  تازه؛ پرامپتِ روتین کوتاه و ثابت و فقط ارجاع به `docs/supervisor/PROMPT.md` / `URGENT_PROMPT.md` با frontmatter ِ
  نسخه‌دار و بایگانیِ نسخه‌های قبلی در `docs/supervisor/archive/`؛ مجوزِ پوش روی `main` در متنِ خودِ روتین.
- **[FINDING]** این پروژه ورودِ کاربر نداشت، به گوگل درایو وصل نبود، و دیسکِ Render آن ۱ گیگ است (پایگاه‌داده هم همان‌جاست).
- **[DECISION]** هویتِ ناظر با توکن (`X-Supervisor-Token` = `SUPERVISOR_TOKEN`، با بازگشت به `EXTERNAL_TOOL_TOKEN`)؛
  اسکریپت‌ها توکن و نشانی را در زمانِ اجرا از Render API می‌خوانند (الگوی Detective-1) — هیچ رازی در ریپو.
- **[DECISION]** فایل‌ها فقط «در راه» روی دیسک (spool)؛ سپس انتقال به `project-management/نظارت و سرکشی/گزارش-NNNN/`
  با رفرنسِ `PM-INS-NNNN-Fnn`، تطبیقِ MD5، و حذفِ نسخهٔ محلی؛ متنِ استخراج‌شده هم به‌صورتِ فایلِ کناری در درایو.
  گزینهٔ ردشده: نگه‌داشتنِ متن/بایت در پایگاه‌داده (الگوی ALLIN1) — خلافِ خواستهٔ صریحِ مالک.
- **[CHANGE]** بک‌اند: `models/inspection.py`، `api/routes/inspection.py`، `services/{gdrive,inspection_files,supervisor_rounds}.py`.
  فرانت: `lib/inspection/*`، `components/inspection/*`، `app/inspection/page.tsx`، ادغام در `Layout.tsx`.
  ناظر: `docs/supervisor/*` (PROMPT v1، URGENT_PROMPT v1، README، RUNLOG، OPEN_ITEMS، INVENTORY)، `scripts/supervisor/*`.
  کامیت‌ها `747b000`، `2bbe78b`، `8b14635`؛ مالک با PR #929 در `main` ادغام کرد و Render دیپلوی کرد (`6d440f9`).
- **[CHANGE]** دو روتین ساخته شد: `trig_0185k7gpGZBvVs9JY9pZHiHJ` (کامل، `37 0 * * 2,5`) و `trig_01SmGK1H3EyJoWpeSBVcqj8F`
  (فوری، `11 */3 * * *`)؛ تا رسیدنِ کد به `main` متوقف ماندند.
- **[VERIFY]** pytest ۷۰۲ قبول / ۳ رد؛ `npm run build` سبز؛ سرتاسری با Chromium روی نسخهٔ محلی (کادر → برگه → ذیلِ برگه →
  urgent → answer با نگهبان‌ها → تأیید → بایگانی)؛ `surface_scan.py` محلی ۱۳ صفحه / ۲۵ نقشه / ۰ شکست.

> **امضا:** `claude-opus-5-5 (Claude Code)` · 2026-10-08 · pytest + next build + سرتاسری با Chromium روی نسخهٔ محلی

## 2026-10-08 (۲) — ارسالِ خودکار، دفترِ کار، ورود با گوگل، و فعال‌سازیِ روتین‌ها

- **[OWNER]** مالک سه الگوی دیگر را هم از دو پروژه خواست: (۱) کامیت/پوش/دیپلوی خودکار پس از هر کار بدونِ کارِ دستی در
  GitHub؛ (۲) ثبتِ دقیقِ همهٔ تغییرات در ریپو؛ (۳) ورود با گوگل و «بدونِ لاگین چیزی نشون نده». پرسید
  `GOOGLE_DRIVE_REFRESH_TOKEN` را از کجا بگیرد (خالی گذاشته) و `SUPERVISOR_TOKEN` چیست؛ خواست همه چیز چک و روتین‌ها
  روشن شوند. اسکرین‌شات: دکمهٔ «اتصال به گوگل درایو» ⇒ `Error 400: origin_mismatch`.
- **[FINDING]** `origin_mismatch` یعنی نشانیِ `https://ai-creator-frontend.onrender.com` در «Authorized JavaScript origins»
  ِ همان OAuth client در Google Cloud Console نیست — تنظیمِ سمتِ گوگل است، نه کد. ورود با گوگل هم به همین نیاز دارد.
  با دکمهٔ اتصال، `GOOGLE_DRIVE_REFRESH_TOKEN` لازم نیست؛ مقدارِ خالی نادیده گرفته می‌شود (`gdrive._refresh_token`).
- **[FINDING]** production روی `6d440f9` زنده است؛ `client_configured: true`، `connected: false`.
- **[FINDING]** ریشه‌یابیِ `.gitignore`: قاعدهٔ `archive/` در ریشه، `docs/supervisor/archive/README.md` را بی‌صدا از ریپو
  بیرون نگه داشته بود (همان کلاسِ باگِ ثبت‌شده در Detective-1). با `!archive/` در `docs/supervisor/.gitignore` رفع شد و
  `scripts/ship.sh` حالا پیش از هر ارسال این را می‌گیرد.
- **[CHANGE]** `SUPERVISOR_TOKEN` (تصادفی، فقط روی Render، هیچ‌جا چاپ نشد) روی سرویسِ بک‌اند تنظیم شد.
- **[BLOCKED]** تنظیمِ `ADMIN_EMAILS` روی Render از این سشن را نگهبانِ مجوز رد کرد ⇒ مالک خودش باید بگذارد.
- **[DECISION]** دیوارِ ورود **خودکار با تنظیمِ `ADMIN_EMAILS` روشن می‌شود** — پیش از آن هیچ مالکی نمی‌تواند وارد شود و
  روشن‌کردنش مالک را از برنامهٔ خودش بیرون می‌انداخت. `AUTH_DISABLED=1` کلیدِ اضطراری است (مثلِ ALLIN1).
  گزینهٔ ردشده: «اولین واردشونده مالک می‌شود» — هر غریبه‌ای که زودتر برسد مالک می‌شد.
- **[DECISION]** دیوار به‌صورتِ یک middleware ِ ASGI روی همهٔ HTTP؛ استثناها: OPTIONS، `/health`، `/`،
  `/api/auth/{config,google,supervisor-session}`، وب‌هوکِ تلگرام، و فراخواننده‌های ماشینی با رازِ خودشان
  (`X-External-Token` ِ workflow ِ GitHub، `X-Admin-Token`، `X-Supervisor-Token`). WebSocketها (پلِ بازرس در اپ‌های
  دیگر) دست نخوردند. فرانت به‌جای ویرایشِ صدها فراخوانی، یک رهگیرِ fetch/XHR/EventSource دارد.
- **[CHANGE]** `core/auth.py`، `api/routes/auth.py`، `models/app_user.py`، `tests/test_auth.py`، `tests/conftest.py`
  (دیوار برای مجموعه‌تستِ قدیمی خاموش)، `frontend/src/lib/auth.tsx` (صفحهٔ ورود + رهگیر)، `app/users/page.tsx`،
  کادرِ حساب و «خروج» در منو؛ لینک‌های تصویر/فایلِ نظارت با `access_token` (فقط GET)؛ اسکریپت‌های مرورگرِ ناظر با
  نشستِ `supervisor` (`/api/auth/supervisor-session`).
- **[CHANGE]** ارسال و ثبت: `scripts/ship.sh`، `scripts/docs_gate.py`، `.claude/settings.json` (+ hook ِ Stop)، `CLAUDE.md`،
  `AGENTS.md`، `GEMINI.md`، `.github/copilot-instructions.md`، همین `docs/WORKLOG.md`؛ پرامپت‌های ناظر نسخهٔ ۲ (نسخهٔ ۱
  بایگانی شد) با وظیفهٔ ثبت در WORKLOG.

> **امضا:** `claude-opus-5-5 (Claude Code)` · 2026-10-08 · pytest (auth + inspection + کل مجموعه) + next build + docs gate

## 2026-10-08 (۳) — بازبینیِ عمیقِ production پس از تنظیماتِ مالک، و رفعِ خطای «scopes that cannot be requested together»

- **[OWNER]** مالک گفت همهٔ کارهای خواسته‌شده (origin در Google Cloud Console، `ADMIN_EMAILS` روی Render) را انجام داده؛
  بازبینیِ عمیق خواست، و اسکرین‌شاتِ تازه: دکمهٔ «اتصال به گوگل درایو» ⇒ `Error 400: invalid_request` —
  «This request contains scopes that cannot be requested together: drive.file, youtube, youtube.force-ssl, youtube.upload».
- **[FINDING]** ریشه: GIS ِ `initCodeClient` به‌طورِ پیش‌فرض `include_granted_scopes` دارد و همهٔ scopeهایی را که این
  OAuth client قبلاً گرفته (این کلاینت در اپِ یوتیوبِ مالک هم استفاده شده) به درخواست اضافه می‌کند؛ گوگل `drive.file`
  را با `youtube.*` در یک درخواست نمی‌پذیرد. خطای origin دیگر نیست (ورودِ مالک با گوگل موفق بود).
- **[CHANGE]** `frontend/src/components/inspection/Panels.tsx`: `include_granted_scopes: false` — فقط `drive.file` خواسته می‌شود.
- **[VERIFY]** production (`47a83b8`): `/api/auth/config` ⇒ `auth_enforced: true`؛ `/api/inspection` بدونِ نشست ⇒ ۴۰۱؛
  متغیرها روی Render: `ADMIN_EMAILS`، `GOOGLE_CLIENT_ID/SECRET`، `SUPERVISOR_TOKEN` (و `GOOGLE_DRIVE_REFRESH_TOKEN` ِ خالی حذف شده).
  Chromium با نشستِ ناظر روی **هر ۱۳ صفحه**: هیچ ۴۰۱/۴۰۳/۵xx از بک‌اند و هیچ خطای صفحه — یعنی رهگیرِ توکن روی همهٔ
  فراخوانی‌ها کار می‌کند؛ بدونِ نشست فقط صفحهٔ ورود. workflow ِ GitHub با `X-External-Token` ⇒ ۲۰۰ (توکنِ غلط ⇒ ۴۰۱)؛
  وب‌هوکِ تلگرام ⇒ ۲۰۰؛ `inspection.py whoami/urgent/pull` ⇒ ناظر شناخته شد، صف خالی؛ `inventory.py --post` ⇒ ۱۶ صفحه؛
  `surface_scan.py` روی production ⇒ ۱۴ صفحه، ۲۳ نقشه، ۰ شکست. روتین‌ها فعال؛ اولین دورِ فوری ۱۲:۱۱ UTC.
- **[TODO]** پس از دیپلوی، مالک «اتصال به گوگل درایو» را دوباره بزند؛ اگر باز خطا بود، متنِ خطا را بفرستد.

> **امضا:** `claude-opus-5-5 (Claude Code)` · 2026-10-08 · بازبینیِ production با Chromium + curl + اسکریپت‌های ناظر

## 2026-10-08 (۴) — «نظارت و سرکشی»: هر قالبی کامل خوانده می‌شود — صوت/ویدیو با رونویسیِ کامل، ZIP ِ بازگشتی، doc/xls/rtf/odf/epub/ایمیل

- **[OWNER]** خواستهٔ مالک برای همهٔ پروژه‌هایش (پس از آنکه در Lifemanager دید ناظر فایلِ پیوست را کامل نمی‌خواند):
  «هر نوع فرمتی باید خونده بشه توسط ناظر … و حتی کامل هم خونده بشه نه خلاصه و یا اوایل اون فایل» — صدا، ویدیو،
  زیپ، انواعِ عکس و متن؛ و «روتین‌ها را اشتباه نگیر، چیزی را حذف نکن، قابلیتی را خراب نکن».
- **[FINDING]** در `backend/app/services/inspection_files.py` ِ پیش از این تغییر:
  `.doc` و `.xls` ⇒ `unsupported`؛ ZIP ⇒ فقط **فهرستِ نام‌ها** (`truncated`)؛ صوت/ویدیو ⇒ `media` («بازش کن و
  گوش کن») که با یک بار گرفتنِ `/raw` بدهی‌اش صاف می‌شد — یعنی ناظر بی‌آنکه صدایی شنیده باشد می‌توانست جواب بدهد
  (ناظرِ خودکار اصلاً نمی‌تواند فایلِ صوتی را «گوش» کند)؛ هر پسوندِ ناشناخته (`.rtf`، `.odt`، `.epub`، `.eml`،
  `.msg`، `.conf`…) ⇒ `unsupported`. CLI ِ ناظر HEIC/TIFF/BMP/AVIF را بی‌تبدیل می‌گذاشت (ابزارِ Read نشانشان
  نمی‌دهد)، زیپ را باز نمی‌کرد، و پاک‌سازیِ `files/` با `unlink` روی زیرپوشه می‌شکست.
- **[FINDING]** روتین‌ها (`trig_01SmGK1H3EyJoWpeSBVcqj8F` فوری، `trig_0185k7gpGZBvVs9JY9pZHiHJ` کامل) فقط به
  `docs/supervisor/URGENT_PROMPT.md` / `PROMPT.md` اشاره می‌کنند ⇒ پرامپتِ اصلی همین فایل‌هاست؛ پیامِ روتین‌ها عوض نشد.
- **[CHANGE]** `services/inspection_formats.py` (تازه): خوانندهٔ کامل برای `.doc` (جدولِ قطعه‌های OLE)، `.xls` (همهٔ
  کاربرگ‌ها)، RTF، ODT/ODS/ODP، EPUB به ترتیبِ spine، `.eml`/`.msg` با **همهٔ پیوست‌ها**، ZIP ِ **بازگشتی** (هر عضو
  از همان `extract()` ِ پروژه رد می‌شود)، SVG، و «هر بایتی که متن است، با هر پسوندی». `extract()` فقط در همان
  نقطه‌هایی که «unsupported»/فهرستِ نام می‌داد به آن وصل شد؛ خواننده‌های موجود (PDF، docx، xlsx، pptx) دست نخوردند.
- **[CHANGE]** صوت/ویدیو (و ZIP ِ دارای آن‌ها) ⇒ وضعیتِ تازهٔ **`pending`** (به‌جای `media`). `services/inspection_media.py`
  (تازه): رونویسیِ **کلمه‌به‌کلمه با برچسبِ زمان** با Gemini (`GEMINI_API_KEY` که روی Render هست؛ ویدیو: + شرحِ هر
  صحنه و نوشته‌های روی تصویر)؛ بالای ۱۵MB از Files API؛ ادامه تا نشانگرِ `<<END>>` (حداکثر ۴۰ دور، رسیدن به سقف ⇒
  `truncated` اعلام می‌شود). بی‌کلید/بی‌مدل ⇒ `failed` **با دلیل** (صف گیر نمی‌کند، ناظر ادعای شنیدن نمی‌کند).
- **[CHANGE]** `models/inspection.py`: `pending` بدهیِ خواندن است و با `/raw` صاف **نمی‌شود**؛ برچسبِ `media` برای
  ردیف‌های قدیمی ماند (حذف نشد).
- **[CHANGE]** `POST /api/inspection/files/{id}/extract` (تازه): بایت‌ها را از دیسکِ موقت/درایو می‌گیرد، با خواننده‌های
  امروز دوباره استخراج و رونویسی می‌کند؛ اگر متن عوض شد، متن را همان‌جا که زندگی می‌کند می‌گذارد
  (`inspection_files.replace_text`: روی دیسکِ موقت، یا فایلِ `.متن.txt` ِ تازه در پوشهٔ همان گزارش در درایو و انتقالِ
  نسخهٔ قبلی به «سطلِ حذف‌شده» — قرنطینه، نه حذف)، کشِ متن را خالی و شمارندهٔ خواندن را صفر می‌کند.
- **[CHANGE]** CLI: `ensure_extracted` در `pull` و `urgent` (برای `pending` و `media` ِ قدیمی) پیش از نوشتنِ کارتابل؛
  `scripts/supervisor/inspection_view.py` (تازه): تصویرها ⇒ PNG (HEIC/TIFF ِ چندصفحه/BMP/AVIF/ICO)، SVG با playwright،
  فریمِ ویدیو هر ۵ ثانیه (imageio-ffmpeg)، زیپ باز روی دیسک، و یادآوریِ دیدنِ همهٔ صفحه‌های PDF؛ پاک‌سازی با
  `shutil.rmtree`؛ `client.raw(..., timeout=)`. `scripts/supervisor/requirements.txt` (تازه).
  `backend/requirements.txt`: `olefile`، `xlrd`، `striprtf`.
- **[CHANGE]** دستورها: `PROMPT.md` v2→**v3** و `URGENT_PROMPT.md` v2→**v3** (بخش‌های «هر قالبی، کامل» و «پیوستی که کد
  است — بخوان، بفهم، خودت بنویس؛ عیناً کپی نکن»؛ معرفیِ `pending`)؛ نسخه‌های قبلی در `archive/`.
- **[TEST]** `backend/tests/test_inspection_formats.py` (doc و msg ِ واقعی از دادهٔ آزمونِ Apache POI در
  `tests/fixtures/inspection_formats/`، xls، rtf، odt، epub، eml با پیوست، zip ِ تو در تو، پسوندِ ناشناخته، `pending`،
  ادامهٔ رونویسی تا `<<END>>` از Files API، بی‌کلید)؛ در `test_inspection.py`: بدهیِ `pending` که با `/raw` صاف نمی‌شود
  و اندپوینتِ extract تا پاسخِ پذیرفته‌شده. تستِ قدیمیِ `"abc"` ِ `.bin` به‌روز شد (بایتِ دودوییِ واقعی هنوز
  `unsupported` است؛ `abc` حالا متن خوانده می‌شود).
- **[FINDING→CHANGE]** `.rtf` در `_TEXTY_EXT` بود ⇒ «متنِ ساده» با **نشانه‌گذاریِ خامِ RTF** (`{\rtf1 \u1587?…`) برمی‌گشت؛
  حالا پیش از شاخهٔ متن به خوانندهٔ RTF می‌رود و کلمه‌ها خوانده می‌شوند (تستِ `test_rtf_with_unicode_escapes`).
- **[EXPERIENCE]** `experiences/review-reads-every-format-in-full.md`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-08 · pytest (کل مجموعه) + next build + docs gate

## 2026-10-09 — ناظرِ خودکار: ثبات‌بخشی به یک تستِ وابسته به دیتابیسِ محلی

- **[FINDING]** `test_get_available_models_excludes_cloud_code_when_disabled_in_db` روی کانتینرِ تازه با `no such table: model_settings` می‌شکست.
- **[CHANGE]** `backend/tests/test_creator_engine_projects_and_cloud_code.py`: `init_db()` پیش از استفاده از `SessionLocal`. کدِ محصول دست نخورد.
- **[VERIFY]** `pytest` کل: ۷۱۹ قبول / ۴ skip؛ `npm run build` سبز؛ درایو در production وصل است.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-09 · pytest + next build

## 2026-10-13 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی (۰ برگه/۰ فایل/۰ فوری)؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ درایو در production وصل با ۰ فایلِ منتظر.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`، `OPEN_ITEMS.md` (بستنِ #۱). کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py`/`inventory.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-13 · pytest + next build + queue/storage در production

## 2026-10-13 — صفِ فوری PM-INS-0001: چیپِ ناظرِ دوره‌ای + کادرها فقط با «ثبتِ گزارش: روشن»

- **[OWNER]** ۱) کنارِ «دورِ فوریِ بعدی» زمانِ دورِ ناظرِ دوره‌ای هم نشان داده شود (اگر زمان‌بندی دارد؛ وگرنه هیچ). ۲) کادرِ رنگیِ گزارش بعد از ثبت روی همان صفحه دیده نمی‌شد و باید به‌رنگِ وضعیتش دیده شود؛ ۳) با خاموش‌بودنِ «ثبتِ گزارش» هیچ کادری در هیچ وضعیتی نمایش داده نشود (کار انجام می‌شود، فقط نمایش نه) و با روشن‌شدن همه برگردند.
- **[FINDING]** مقایسهٔ زبانه `b.g.tab !== tabNow` سخت‌گیرانه بود: برچسبِ زبانه شاملِ شمارنده/نشان است و بعد از ثبتِ برگه عوض می‌شد ⇒ کادر کنار می‌رفت.
- **[CHANGE]** `frontend/src/lib/inspection/highlights.tsx`: `sameTab` (بی‌اعتنا به رقم و فاصله)، `readCaptureActive`/`notifyCaptureChanged`/`CAPTURE_ACTIVE_KEY`؛ کادرها فقط وقتی کلیدِ «ثبتِ گزارش» روشن است رسم می‌شوند (داده و کارِ ناظر دست‌نخورده). `provider.tsx`: تغییرِ کلید رویداد می‌فرستد. `Board.tsx`: `FullRoundChip` از `/schedule` (`full.next_at`)، فقط اگر مقدار داشته باشد.
- **[VERIFY]** `npm run build` سبز؛ pytest در `ship.sh`. عکسِ «بعد» گرفته نشد (دیپلوی نشده).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-13 · next build + pytest

## 2026-10-16 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`، و تازه‌سازیِ `INVENTORY.md`/`inventory.json`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد (playwright نصب نبود).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-16 · pytest + next build + inventory

## 2026-10-20 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip (پس از بازنصبِ Pillow در کانتینر)؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-20 · pytest + next build

## 2026-10-27 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`، تازه‌سازیِ `INVENTORY.md`/`inventory.json`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-27 · pytest + next build

## 2026-10-30 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-10-30 · pytest + next build

## 2026-11-03 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-03 · pytest + next build

## 2026-11-06 — ناظرِ خودکار: دورِ سبک، بدونِ برگه

- **[VERIFY]** کارتابل خالی؛ pytest ۷۱۹ قبول/۴ skip؛ `npm run build` سبز؛ production healthy.
- **[CHANGE]** فقط ثبت: `RUNLOG.md`، `runs.jsonl`، تازه‌سازیِ `INVENTORY.md`/`inventory.json`. کدِ محصول دست نخورد.
- **[TODO]** `surface_scan.py` این دور اجرا نشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-06 · pytest + next build

### 2026-11-10 — اجرای ۹ ناظر (فقط ثبت)
- **VERIFY:** pytest ۷۱۹ سبز، build سبز، production healthy، کارتابل خالی. کدِ محصول دست نخورد.
- **CHANGE:** افزودنِ ورودی به `docs/supervisor/RUNLOG.md` و `runs.jsonl`.
— ناظرِ خودکار (Claude)

### 2026-11-13 — اجرای ۱۰ ناظر (فقط ثبت)
- **VERIFY:** pytest ۷۱۹ سبز، build سبز، production healthy، کارتابل خالی، inventory بدونِ کاهش. کدِ محصول دست نخورد.
- **CHANGE:** افزودنِ ورودی به `docs/supervisor/RUNLOG.md` و `runs.jsonl`؛ بازتولیدِ `INVENTORY.md`/`inventory.json`.
— ناظرِ خودکار (Claude)

## 2026-11-15 (۱) — طرحِ ۱۲ بندیِ مالک؛ بند ۱: «مرکز نظارت» ⇐ «اتاق فرمان»

- **[OWNER]** مالک طرحی ۱۲ بندی داد که بند به بند و با راستی‌آزمایی انجام شود: (۱) تغییرِ نامِ «مرکز نظارت» چون با
  «نظارت و سرکشی» هم‌نام است؛ (۲) صفحهٔ «مناظره» به چتِ سیارِ آگاه از همهٔ پروژه تبدیل شود؛ (۳) «پروژه‌ها» و «نمودارها»
  بی‌هیچ کاهشِ قابلیت در یک صفحه ادغام و در منو بلافاصله پس از «خانه» بیاید؛ (۴) سیم‌کشیِ «آرشیو» پس از این تغییرات
  درست شود؛ (۶) «مدل‌ها» و «تنظیمات» ادغام و همهٔ زیربخش‌ها راستی‌آزمایی/اصلاح شوند؛ (۷) ربات تلگرام نباید آسیب ببیند؛
  (۸) بررسیِ کاملِ «مرکز نظارت» از روی مستندات و کد، نه حدس؛ (۹) خانه مرتب و خودکار هم‌گام با صفحه‌ها؛ (۱۰) دایرهٔ
  راهنما همیشه خودکار به‌روز؛ (۱۱) صفحهٔ «جزوه و دفتر کار» به الگوی Detective-1 (فقط الگوبرداری، بدونِ تغییر در آن ریپو)؛
  (۱۲) تبِ «بازرس ویژه» (چت، ضبطِ آزاد/داخلِ پروژه، اسکرینِ کنارِ چت، و کنترلِ مرورگر مثلِ افزونهٔ Claude) اصلاح و تقویت شود.
- **[FINDING]** دکمه‌های تلگرام به `/oversight?tab=…` لینک می‌دهند (`notification_service.py`) ⇒ نشانیِ صفحه نباید عوض شود.
- **[DECISION]** نامِ تازه «اتاق فرمان» (پروژه‌ها) — کارِ این صفحه پایش، اسکن، تسک‌سازی، اجرا و تأییدِ مخازن است؛ «نظارت و
  سرکشی» همان برگه‌های مالک می‌ماند. نشانیِ `/oversight` ثابت ماند.
- **[CHANGE]** جایگزینیِ «مرکز نظارت» ⇐ «اتاق فرمان» در همهٔ متن‌های فرانت (منو، خانه، سرِ صفحه، بازرس ویژه) و پیام‌های
  تلگرامِ بک‌اند. داده‌های تست دست نخورد.
- **[VERIFY]** `grep` صفر موردِ باقی‌مانده در `frontend/src` و `backend/app`؛ pytest و build در ship.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · grep + pytest + next build (ship.sh)

## 2026-11-15 (۲) — بند ۲: «مناظره» ⇐ «دستیار» ِ سیار در همهٔ صفحه‌ها

- **[OWNER]** صفحهٔ مناظره با محتوای فعلیِ پروژه هم‌راستا نیست؛ یا حذف شود یا به چتِ سیاری در همهٔ صفحه‌ها تبدیل شود
  که برای هر کاری کمک کند، به همه چیز اشراف داشته باشد و با هر پیشرفت/اصلاحِ کوچک خودکار آگاه شود.
- **[DECISION]** حذف نه (قاعدهٔ «هیچ قابلیتی حذف نمی‌شود»): `/debate` و `/api/debate/*` دست‌نخورده می‌مانند (قرنطینه، بیرون
  از منو، با نوارِ «بایگانی» و پیوند از آرشیو). ایدهٔ مناظره داخلِ چت ماند: گزینهٔ «چند مدل» تا ۴ مدل را هم‌زمان می‌پرسد.
- **[DECISION]** اشرافِ همیشگی بدونِ هیچ متنِ ثابت: هر پرسش بافتِ زنده می‌سازد — نقشهٔ صفحه‌ها و راهنمای صفحهٔ جاری
  (از فرانت)، ۶ ورودیِ آخرِ WORKLOG + ورودی‌های مرتبط با پرسش، ۱۵ کامیتِ آخرِ `main` (مستقیم از GitHub)، و شمارشِ
  زندهٔ «اتاق فرمان» و «نظارت و سرکشی».
- **[FINDING]** ایمیجِ بک‌اند روی Render فقط از `./backend` ساخته می‌شود (`dockerContext: ./backend`) ⇒ `docs/` در کانتینر
  نیست. راه: `services/repo_docs.py` فایل‌ها را از GitHub (`main`، کشِ ۹۰ث، با بازگشت به نسخهٔ محلی/آخرین نسخه) می‌خواند.
- **[CHANGE]** بک‌اند: `services/assistant.py`، `services/repo_docs.py`، `api/routes/assistant.py` (`/api/assistant/{models,ask,conversations}`؛
  پشتِ دیوارِ ورود)، ثبت در `main.py`. گفت‌وگوها در `storage/assistant/*.json` (حذف = انتقال به `deleted/`).
  فرانت: `lib/siteMap.ts` (رجیستریِ واحدِ صفحه‌ها؛ منوی `Layout.tsx` از آن ساخته می‌شود و «مناظره» از منو بیرون رفت)،
  `components/AssistantChat.tsx` (دایرهٔ سبز، پایینِ چپ بالای دایرهٔ راهنما)، نوارِ بایگانی روی `/debate`.
  دروازهٔ مستندات: هر `page.tsx` باید در `siteMap.ts` ثبت باشد.
- **[VERIFY]** `tests/test_assistant.py` (۶ تست: خواندن/شکستنِ WORKLOG، ذخیره و ادامهٔ گفت‌وگو، چند مدل، بایگانی بی‌حذف،
  پیامِ خالی، ثبتِ مسیر پشتِ دیوار)؛ اجرای محلیِ بک‌اند+فرانت و Playwright: پنل باز شد، پیامِ «مدلی فعال نیست» درست آمد؛
  `build_context` واقعی از GitHub خواند (`WORKLOG (github, 16 ورودی)`, `GitHub commits (15)`).
- **[TODO]** بند ۴: تبِ «گفت‌وگوهای دستیار» در آرشیو (`/archive?tab=assistant`).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + Playwright محلی

## 2026-11-15 (۳) — بند ۳: «پروژه‌ها» + «نمودارها» ⇐ یک صفحه، بلافاصله پس از «خانه»

- **[OWNER]** دو صفحهٔ `/projects` و `/diagrams` هم‌راستا هستند؛ زیرِ یک صفحه ادغام شوند بی‌هیچ آسیب یا کاهشِ قابلیت (حتی
  کوچک‌ترین) و بی‌به‌هم‌خوردنِ سیم‌کشی؛ در منو گزینهٔ بعد از «خانه» باشد.
- **[DECISION]** کدِ دو صفحه **بی‌تغییر** (فقط نامِ تابعِ export) با `git mv` به `components/views/ProjectsView.tsx` و
  `components/views/DiagramsView.tsx` رفت؛ صفحهٔ تازهٔ `/projects` فقط بینِ آن دو تب می‌زند (`?view=diagrams`). هر نما بارِ
  اولِ باز شدن mount و سپس پنهان نگه داشته می‌شود تا تعویضِ تب کارِ نیمه‌تمام (نمودارِ در حالِ ساخت، import ِ باز) را از
  دست ندهد. `/projects?id=…` همچنان کار می‌کند؛ `/diagrams` به `/projects?view=diagrams` هدایت می‌شود (پیوندهای قدیمی سالم).
  `/projects/[id]` (صفحهٔ هر پروژه و «بازرس ویژه») دست نخورد.
- **[CHANGE]** `app/projects/page.tsx` (تب‌ها)، `app/diagrams/page.tsx` (هدایت)، `lib/siteMap.ts` (منو: «پروژه‌ها و نمودارها»
  دومین گزینه؛ «نمودارها» بیرون از منو با `movedTo`)، `scripts/supervisor/inventory.py` (منو را از `siteMap.ts` می‌خواند).
- **[FINDING]** سیاههٔ ناظر: دکمه‌های صفحه‌ها ۴۶۷⇐۴۳۹ و دکمه‌های کامپوننت‌ها ۱۳۲⇐۱۶۵ — **جابه‌جایی است نه کاهش** (جمع ۵۹۹⇐۶۰۴).
  منو ۱۱⇐۹ آگاهانه است: «مناظره» (بند ۲، قرنطینه) و «نمودارها» (اکنون تب). ناظرِ خودکار این را کاهش نشمارد.
- **[VERIFY]** build سبز؛ Playwright محلی: `/projects` دو تب، تبِ نمودارها کامل (رسمِ خودکار، نمونه‌ها، پیش‌نمایشِ Mermaid)،
  `/diagrams` ⇐ `/projects?view=diagrams`، بی‌خطای کنسول.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · next build + Playwright محلی + inventory

## 2026-11-15 (۴) — بند ۴: سیم‌کشیِ «آرشیو» پس از بندهای ۱ تا ۳

- **[OWNER]** آرشیو پس از تغییرات درست سیم‌کشی شود؛ «مناظرات» که کنار می‌رود، چیزِ دیگری جایش را بگیرد و خودش جایی در پروژه پیدا کند.
- **[FINDING]** همهٔ مسیرهای آرشیو بررسی شد: `/api/debate/`، `/api/debate/{id}`، `/api/upload/files`، `GET|DELETE /api/upload/file/{id}`،
  `/api/simple/projects`، `DELETE /api/simple/projects/{id}` — همه در بک‌اند هستند. **ایراد:** پیوندِ «دانلود» ِ فایل‌ها `<a href>` ِ
  خام بود و پشتِ دیوارِ ورود (بدونِ هدرِ Authorization) 401 می‌گرفت.
- **[CHANGE]** `app/archive/page.tsx`: تبِ نخست «گفت‌وگوهای دستیار» (فهرست، جست‌وجو/مرتب‌سازی، نمایشِ کامل، «ادامه در دستیار»،
  بایگانی بی‌حذف)، «مناظره‌های قدیمی» تبِ آخر با همهٔ امکاناتِ قبلی (جزئیات، خروجیِ JSON، پیوند به `/debate` ِ بایگانی‌شده)؛
  `?tab=` (assistant|files|projects|debates)؛ کارتِ آمارِ چهارم؛ دانلود با `withToken()`.
  `AssistantChat.tsx`: رویدادِ `assistant:load` گفت‌وگوی ذخیره‌شده را در چت باز می‌کند (کامیتِ `cab12af`).
- **[CORRECTION]** کامیتِ `cab12af` بدونِ این ورودی و بدونِ خطِ `.gitignore` ارسال شد (یک `sed` شکست خورد و زنجیره قطع شد)؛
  این ورودی و `backend/storage/assistant/` در `.gitignore` در کامیتِ بعدی اضافه شد. هیچ دادهٔ گفت‌وگویی کامیت نشده بود.
- **[VERIFY]** build سبز؛ Playwright محلی با یک گفت‌وگوی نمونه: فهرست، مودالِ گفت‌وگو و «ادامه در دستیار» (چت با همان پیام‌ها باز شد).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · next build + Playwright محلی

## 2026-11-15 (۵) — بند ۶: «مدل‌ها» + «تنظیمات» ⇐ «مدل‌ها و تنظیمات»، با بررسیِ تک‌تکِ زیربخش‌ها

- **[OWNER]** دو صفحهٔ `/models` و `/settings` ادغام شوند بی‌آنکه چیزی کم شود، و همهٔ زیرقسمت‌ها و جزئیاتشان از نظرِ عملکرد و
  صحت بررسی و اصلاح شوند. (بند ۵ در فهرستِ مالک نبود؛ شماره‌ها همان شماره‌های مالک است.)
- **[DECISION]** همان الگوی بند ۳ و یک کامپوننتِ مشترک: `components/ViewHub.tsx` (نما بارِ اول mount و سپس پنهان نگه داشته می‌شود؛
  `?view=`). کدِ دو صفحه بی‌تغییر با `git mv` به `components/views/{SettingsView,ModelsView}.tsx` رفت. `/settings` پیش‌فرض
  «کلیدها و تنظیمات» است تا همهٔ پیوندهای «به تنظیمات بروید» (موتور خالق، اتاق فرمان، بازرس ویژه، …) هنوز به کلیدها برسند؛
  `/models` ⇐ `/settings?view=models`. `/projects/page.tsx` هم به `ViewHub` منتقل شد (رفتار همان).
- **[CHANGE]** `SettingsView`: `?tab=api|deploy|config|limits|logs|notifications|usage` تبِ درونی را باز می‌کند.
- **[FINDING]** ابزارِ تازهٔ `scripts/check_frontend_api.py` (مسیر + متد هر فراخوانی را با OpenAPI ِ بک‌اند تطبیق می‌دهد): ۶۴ فراخوانیِ
  دو صفحه و کامپوننت‌هایشان (`RenderLogsPanel`، `NotificationSettingsPanel`، `AIUsagePanel`، `ExtractionDefaultPicker`،
  `services/api.ts`) مسیر دارند. **دو ایرادِ واقعی در تبِ «پیکربندی»:** ذخیره `PUT /api/config` می‌فرستاد که وجود ندارد (405 —
  ذخیره همیشه شکست می‌خورد)، و بارگذاری کلیدهای تختی (`data.max_tokens`) را می‌خواند که API هرگز نمی‌دهد (همیشه پیش‌فرض نشان می‌داد).
- **[CHANGE]** بارگذاری از `config.processing` و ذخیره با `PUT /api/config/processing` (`max_tokens_per_model`، `request_timeout`،
  `retry_count`، و فیلدِ تازهٔ `default_temperature` در `ProcessingConfig`/`ProcessingConfigUpdate`). یادداشتِ صادقانه روی تب:
  بیشترِ سرویس‌های AI هنوز مقدارِ خودشان را می‌فرستند (`grep`: هیچ مصرف‌کننده‌ای از `max_tokens_per_model`/`retry_count` نمی‌خواند).
- **[VERIFY]** `tests/test_config_processing_roundtrip.py` (ذخیره و بازخوانی؛ و اینکه `PUT /api/config` واقعاً 405 است)؛ build سبز؛
  Playwright محلی روی هر ۷ تبِ تنظیمات + دو حالتِ مدل‌ها: صفر خطای کنسول و صفر پاسخِ ≥400 جز `POST /api/render/services/refresh`
  (400 = کلیدِ Render محلی تنظیم نیست؛ رفتارِ درست)؛ «ذخیرهٔ تنظیمات» ⇐ «تنظیمات ذخیره شدند» و مقادیر برگشتند؛ toggle/ویرایش/
  batch ِ مدل‌ها با curl رفت‌وبرگشت شد؛ `/models` ⇐ `/settings?view=models`.
- **[TODO]** ۱۲ فراخوانیِ بی‌مسیر در `oversight/page.tsx` و `projects/[id]/page.tsx` (فهرستِ `check_frontend_api.py`) — در بندهای ۸ و ۱۲ بررسی می‌شوند.
- **[TODO]** مصرفِ واقعیِ پیش‌فرض‌های «پیکربندی» در `ai_manager` تصمیمِ جداست (رفتارِ همهٔ مدل‌ها را عوض می‌کند).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + check_frontend_api + Playwright محلی

## 2026-11-15 (۶) — بند ۷: ربات تلگرام و فرانت هم‌گام — یک شکستگیِ قدیمی رفع و قفلِ تستی

- **[OWNER]** سیم‌کشیِ پروژه به قابلیت‌های ربات تلگرام نباید به هم بخورد؛ تغییراتِ بالا و بعدی ابداً نباید به ربات آسیب بزنند و
  باید هم‌گام پیش بروند.
- **[FINDING]** ربات فقط از بک‌اند کار می‌کند (`/api/notifications/telegram/*`، `notification_service.py`) و بندهای ۱ تا ۶ هیچ مسیرِ API
  را عوض نکردند. پیوندهای ربات به فرانت: `/`، `/oversight`، `/oversight?tab=tasks|reports|ideas|watched|repos` (و `&watched=<id>`)،
  `/settings`، `/settings?tab=usage` — همه هنوز صفحه دارند (`/oversight` در بند ۱ عمداً ثابت ماند).
- **[FINDING]** **شکستگیِ قدیمی:** «اتاق فرمان» `?tab=` را از نشانی نمی‌خواند ⇒ همهٔ دکمه‌های «📋 تسک‌ها»، «📊 گزارش‌ها»، «💡 ایده‌ها»
  … روی تبِ پیش‌فرض باز می‌شدند؛ `/settings?tab=usage` هم تا بند ۶ نادیده گرفته می‌شد. متن‌های «مرکز نظارت» ⇐ «اتاق فرمان» در
  پیام‌های ربات فقط نمایشی‌اند (دکمه‌ها URL هستند، هیچ تطبیقِ متنی روی آن‌ها نیست).
- **[CHANGE]** `oversight/page.tsx`: یک بار در بارگذاری `tab` و `watched` را از نشانی می‌خواند.
- **[CHANGE]** تستِ نگهبانِ تازه `tests/test_telegram_frontend_links.py`: هر پیوندِ `{base}/…` در بک‌اند باید به صفحه‌ای واقعی در
  `frontend/src/app` برسد و هر `?tab=` باید در فهرستِ تب‌هایی باشد که آن صفحه از نشانی می‌پذیرد؛ وبهوکِ تلگرام باید عمومی بماند.
  ⇐ هر تغییرِ آیندهٔ صفحه/تب که ربات را بشکند، ارسال را متوقف می‌کند.
- **[VERIFY]** تست ۴/۴ (۳۸ پیوند یافت شد)؛ Playwright محلی: هر شش پیوندِ نمونهٔ ربات روی تبِ درست باز شد.
- **[TODO]** بررسیِ زندهٔ ربات روی production (getWebhookInfo) از این سشن ممکن نبود — کلیدِ بک‌اندِ این پروژه در اختیارِ سشن نیست؛
  ناظرِ خودکار یا مالک می‌تواند از تبِ «نوتیفیکیشن» دکمهٔ «تست Telegram» را بزند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + Playwright محلی

## 2026-11-15 (۷) — بند ۸: بررسیِ کاملِ «اتاق فرمان» از روی کد، مستندات و تاریخچه — ۱۸ ایرادِ تأییدشده رفع شد

- **[OWNER]** «مرکز نظارت» (اکنون «اتاق فرمان») کاملاً بررسی شود؛ همهٔ مستندات خوانده شود تا دقیق — نه از حدس — فهمیده شود چه
  می‌کرد و چه می‌کند؛ ایده‌های مالک مدت‌ها رسیدگی نشده و خطاهایش باید گرفته شود.
- **[FINDING]** کلون کم‌عمق بود (۹۵ کامیت)؛ با `git fetch --unshallow` همهٔ ۴٬۴۹۴ کامیت آمد. این بخش ۳۸۵ کامیت دارد: ساخت از ۹ مه تا ۲۸ ژوئن ۲۰۲۶،
  سپس ۴٫۵ ماه بی‌تغییر. README/ARCHITECTURE/ROADMAP آن را نمی‌شناسند — مستندِ واقعی docstring ها، برچسب‌های ایده در کد و متنِ کامیت‌هاست.
- **[DECISION]** پنج بازبینِ فقط‌خواندنیِ موازی (صفحه، هستهٔ سرویس، اسکنِ عمیق، اجرا/تأیید، مستندات+تاریخچه)؛ هر ایرادِ گزارش‌شده پیش از رفع
  **خودم در کد تأیید کردم**؛ فقط ایرادهای روشن و کم‌خطر رفع شد؛ هر چه رفتار یا هزینه را عوض می‌کند به تصمیمِ مالک سپرده شد.
- **[CHANGE]** سندِ کامل: `docs/handbook/OVERSIGHT.md` (هدف، تاریخچهٔ فاز به فاز با SHA، نقشهٔ صفحه، جریان‌ها، اسکن، اجرا، تأیید، زمان‌بند،
  ذخیره‌سازی، وابستگی‌های ربات، ۱۸ رفع، ۱۳ ایرادِ باز).
- **[CHANGE]** بک‌اند: `routes/oversight.py` (۱۸ فیلدِ جاافتادهٔ `WatchedUpdate` + پاک‌کردنِ نشانی‌ها با null؛ ذخیرهٔ واقعیِ `verify-v6-config`)،
  `oversight_service.py` (قفلِ تک‌نوبتِ زمان‌بند، عقب‌نشینیِ ۱ساعته پس از اسکنِ ناموفق، نادیده‌گرفتنِ آرشیوشده‌ها، بازیابیِ `running` ⇐ `failed`
  در بارگذاری، ۲ تنظیمِ runner، `runtime_auth_recipe`، کلیدِ ماشینیِ خودفراخوانی، علامت‌گذاریِ اسکن‌های قطع‌شده)، `oversight_deep_scan_service.py`
  (صفرکردنِ stop/pause، پیامِ شروع پس از توکن، `passes_total` ِ واقعی، `mark_interrupted_scans`)، `external_prompts.py` (نگهبانِ بی‌پیشرفت با
  `run_at` و بی‌گزارشِ جاری؛ آزادسازیِ قفلِ verify در خطا)، `removesuffix` در `inspector_scan_bridge.py`، `inspector_proposal_executor.py`،
  `scan_v5/comprehensive_inventory.py`.
- **[CHANGE]** فرانت: `oversight/page.tsx` (ref ِ پرامپتِ ادامه و تابعِ verify ِ auto-loop، بنرِ سقفِ دور، تازه‌سازیِ زنده، `found:false`، پایانِ
  polling روی stopped/interrupted، ادغامِ ترجیحاتِ نما، وابستگیِ کانبان، خطای تاریخچهٔ verify)، `projects/[id]/page.tsx` (مسیرِ درستِ scan).
- **[FINDING]** سه موردِ «بی‌مسیر» ِ `check_frontend_api.py` در `oversight/page.tsx` مثبتِ کاذب بودند (عبارتِ `${…}` در نشانی). پنج موردِ
  `projects/[id]/page.tsx` واقعاً بی‌مسیرند (`/api/creator/projects/{id}/generate`، `/api/projects/{id}/deploy/render`، `/files`، `/files/{path}`،
  `/health/validate`) — در بند ۱۲ (همان صفحه) رفع می‌شوند.
- **[VERIFY]** pytest ۷۳۸ سبز (۸ تستِ تازه: `test_oversight_watched_update_schema.py`، `test_oversight_audit_fixes_2026_11_15.py`)؛ build سبز؛
  محلی: PATCH ِ سه تنظیم و بازخوانی؛ در مرورگر کلیکِ «logic audit» ⇐ ری‌لود ⇐ ماندگار و روی سرور `True`؛ هر پنج تب بی‌خطای کنسول/شبکه.
- **[TODO]** ۱۳ ایرادِ بازِ `OVERSIGHT.md` §۱۲ نیازمندِ تصمیمِ مالک (به‌ویژه رشدِ دیسک، done ِ بی‌تأیید، آسان‌گیریِ verify، runner ِ دستی).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + Playwright محلی + بازبینیِ پنج‌گانه با تأییدِ دستی

## 2026-11-15 (۸) — بندهای ۹ و ۱۰: خانهٔ خودکار و دایرهٔ راهنمای همیشه به‌روز

- **[OWNER]** (۹) صفحهٔ خانه مرتب شود و طوری باشد که هر تغییرِ بعدی در صفحه‌ها خودکار سینک شود. (۱۰) دایرهٔ راهنمای پایینِ هر صفحه
  به‌روز شود و طوری در پروژه ثبت شود که همیشه خودکار به‌روز بماند.
- **[FINDING]** خانه فهرستِ دستیِ ۹ کارت داشت (هنوز «مناظره»، «نمودارها» و «تنظیمات» ِ جدا) و عنوانِ «سیستم مناظره AI». راهنما فقط برای ۷ صفحه
  دادهٔ دستی داشت (`helpData.ts`)؛ روی «اتاق فرمان»، «نظارت و سرکشی»، «مرکز دانش»، «آرشیو» و … اصلاً دیده نمی‌شد؛ راهنمای «مدل‌ها» پس از ادغام دیگر باز نمی‌شد.
- **[DECISION]** هیچ فهرستِ دستیِ تازه: همه از رجیستریِ `lib/siteMap.ts` (که دروازهٔ مستندات صفحهٔ بی‌ثبت را رد می‌کند) + دادهٔ زنده.
- **[CHANGE]** خانه (`app/page.tsx`): نام و هدفِ برنامه از `APP_NAME`/`APP_TAGLINE` (منوی کناری، سرِ موبایل و عنوانِ مرورگر هم همین‌ها)؛ وضعیتِ زنده
  (مدل‌های فعال، مخازنِ اتاق فرمان و توکن‌ها، تسک‌های فعال، برگه‌های بازِ نظارت)؛ کارت‌ها گروه‌بندی‌شده از رجیستری با پیوندِ مستقیم به هر تب؛
  «تازه‌ها»: آخرین ورودی‌های دفتر کار با امضا و آخرین کامیت‌ها، زنده از GitHub؛ دکمهٔ «از دستیار بپرس».
- **[CHANGE]** راهنما: `resolvePageHelp` (نام و تب‌های فعلی از رجیستری؛ متنِ دستی هر جا هست حفظ؛ برای صفحهٔ بی‌متن، راهنمای خودکار؛ در صفحه‌های
  ادغامی راهنمای نمای باز — `/settings?view=models` ⇐ مدل‌ها)؛ دو تبِ زنده: «📍 این صفحه الان» (بخش‌ها، تب‌ها، دکمه‌ها و ورودی‌هایی که همین الان روی
  صفحه‌اند) و «🕒 تغییراتِ اخیر» (کامیت‌های فایل‌های همان صفحه از GitHub؛ `files` در رجیستری).
- **[CHANGE]** بک‌اند: `routes/handbook.py` — `GET /api/handbook/recent` و `GET /api/handbook/changes?files=` (زنده از GitHub با `repo_docs`؛ مسیرِ ناامن رد).
- **[VERIFY]** `tests/test_handbook_routes.py` (۲ تست) + تست‌های مرکز دانش به رجیستری منتقل شد؛ build سبز؛ Playwright محلی: خانه، راهنمای «اتاق فرمان»
  (۲ بخش، ۲۵ دکمه، ۲۶ ورودی خوانده شد؛ ۱۰+ کامیتِ واقعی)، «مدل‌ها» ِ ادغامی و «آرشیو»؛ بی‌خطای کنسول.
- **[TODO]** پیوندِ «دفتر کار ←» در خانه به `/handbook` است که در بند ۱۱ (بلافاصله بعد) ساخته می‌شود.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + Playwright محلی

## 2026-11-15 (۹) — بند ۱۱: صفحهٔ «جزوه و دفتر کار» (الگوی Detective-1، زنده از GitHub)

- **[OWNER]** برای مستندسازیِ دقیق‌تر و بی‌تداخل با مستندسازیِ داخلِ گیت، چیزی مشابهِ Detective-1 (`/handbook?doc=HANDBOOK`) ساخته شود: صفحه‌ای
  به نامِ «جزوه و دفتر کار» که با GitHub متصل باشد و هم‌زمان سینک شود؛ همه‌چیز را دقیق ثبت کند — نه فقط کارِ سشن‌ها، بلکه کارهای جزئی و
  درشتِ مدل‌ها و سایرِ تغییرات؛ هر بخشی که در پروژهٔ نمونه هست اینجا هم بیاید و همان رفتارها را ثبت و سینک کند؛ فهرست‌بندی شود، جزوه شود،
  خروجی داشته باشد، فهرست‌ها مدام به‌روز شوند؛ ترتیبِ بعضی بر اساسِ تاریخ و بعضی بر اساسِ محتوا/عنوان؛ مطلبِ بی‌فهرست در جای مناسب فهرست بگیرد.
- **[FINDING]** Detective-1 (فقط خوانده شد): `docs/handbook/{HANDBOOK,PROGRESS}.md` + `docs/WORKLOG.md` از دیسکِ سرور خوانده می‌شوند (rootDir
  backend + buildFilter `docs/**`)؛ نمودارِ روند Mermaid ِ دستی است؛ قاعدهٔ «پس از هر کار HANDBOOK + PROGRESS». اینجا ایمیج فقط `./backend` است.
- **[DECISION]** همه زنده از GitHub (`repo_docs`)، پس سینکِ هم‌زمان بی‌دیپلوی؛ اسناد **کشف** می‌شوند (هر `.md` ِ تازه در `docs/handbook`،
  `docs/supervisor`، `experiences` خودش ظاهر می‌شود)؛ دو سندِ **خودکار** تا هیچ کاری گم نشود: «تاریخچهٔ تغییرات» (همهٔ کامیت‌های main از هر
  سشن/مدل/روتین/انسان، روزبه‌روز، همگام‌سازی‌های پرامپت جمع‌شده) و «فعالیتِ مدل‌ها» (فراخوانی‌های مدل از `ai_logs` روزبه‌روز×مدل، اجرا/تأییدهای
  اتاق فرمان، گفت‌وگوهای دستیار). نمودارِ روند برخلافِ Detective-1 دستی نیست — از جدولِ PROGRESS کشیده می‌شود (هرگز ناهم‌خوان نمی‌شود).
- **[CHANGE]** اسناد: `docs/handbook/HANDBOOK.md` (واژه‌نامه، نقشه، هر زیرسامانه، تصمیم‌های کلیدی، کارهای باز)، `docs/handbook/PROGRESS.md`
  (۱۸ رویداد از ۲۰۲۶-۰۱-۰۳، شمارِ کامیت‌ها از تاریخچهٔ کامل). بک‌اند `routes/handbook.py`: `/docs` (فهرستِ گروه‌بندی، `order` = date|content)،
  `/doc/{slug}`، `/search`، `/export` (یک فایلِ Markdown ِ همه یا انتخابی)؛ `repo_docs.commits_page` و `list_dir` (GitHub ∪ نسخهٔ محلی).
  فرانت `app/handbook/page.tsx`: فهرستِ گروه‌ها، فهرستِ هر سند با جست‌وجو (تاریخی‌ها «جدیدترین اول» با کلیدِ ⇅)، لنگرِ عنوان با قاعدهٔ GitHub،
  پیوندِ میانِ اسناد، Mermaid، نمودارِ PROGRESS، جست‌وجوی سراسری، خروجیِ این سند/همه، چاپ/PDF (منو و دکمه‌های شناور در چاپ پنهان). منو + خانه + راهنما
  از رجیستری (`/handbook`، با تب‌های `?doc=`).
- **[CHANGE]** قاعده‌ها: `AGENTS.md` و `CLAUDE.md` («جزوه همیشه زنده»)؛ `scripts/docs_gate.py` §۷: بخشِ HANDBOOK بی‌سطر در «فهرست»، لنگرِ ناموجود در
  پیوندهای جزوه، و PROGRESS ِ عقب‌تر از آخرین ورودیِ WORKLOG ⇒ ارسال رد می‌شود (آزمونِ جهشی: سه خطای ساختگی هر سه گرفته شد).
- **[VERIFY]** `tests/test_handbook_routes.py` (۴ تست)؛ pytest ۷۴۲ سبز؛ build سبز؛ Playwright محلی: جزوه، پیوند به «اتاق فرمان»، نمودارِ PROGRESS،
  فهرستِ WORKLOG جدیدترین‌اول، جست‌وجوی «تلگرام» ۲۸ نتیجه، لنگرِ عمیق §۱۲، تاریخچهٔ کامیت‌ها؛ صفر خطای کنسول.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build + docs gate (با آزمونِ جهشی) + Playwright محلی

## 2026-11-15 (۱۰) — بند ۱۲-الف: اسکرینِ کنارِ چتِ «بازرس ویژه» و ضبط — ریشه: دیوارِ ورود

- **[OWNER]** (بند ۱۲) «بازرس ویژه»: چتِ هوشمند با ضعیف‌ترین مدل‌ها بهترین خروجی را بدهد؛ بخشِ ضبطِ آزاد/داخلِ پروژه (لاگِ همه‌چیز، ویدیو، ارسال با
  پرامپت) ضعیف و خراب شده؛ اسکرینِ فرانتِ پروژه کنارِ چت خراب است و یک به‌روزرسانیِ قبلی بدترش کرد — با احتیاط درست شود و همیشه خودش را اصلاح کند؛
  سپس مثلِ افزونهٔ Claude بتواند فرم پر کند، در سایت‌ها کار کند و موس را در دست بگیرد، با همهٔ مدل‌ها، و همه‌چیز ثبت شود.
- **[DECISION]** چهار بازبینِ فقط‌خواندنی (چت، ضبط، اسکرین، طراحیِ عاملِ مرورگر)؛ اجرا در چهار گام: ۱۲-الف اسکرین و ضبط، ۱۲-ب چت برای مدل‌های ضعیف،
  ۱۲-ج عاملِ مرورگر، ۱۲-د پنج فراخوانیِ بی‌مسیرِ صفحهٔ پروژه.
- **[FINDING]** ریشهٔ مشترکِ «اسکرین خراب است» و «ضبط خراب است»: iframe ِ کنارِ چت `/api/render/inspector/proxy/{پروژه}/…` است (پروکسیِ بک‌اند از
  فرانتِ پروژه، از `193426b9` ۲۰۲۶-۰۲-۲۲). از دیوارِ ورود (`5f941b48`، ۲۰۲۶-۱۰-۰۸) هر بارِ صفحه و هر فایلِ آن 401 می‌گرفت (iframe هدرِ Authorization
  نمی‌فرستد) ⇒ اسکرین JSON ِ خطا نشان می‌داد، `onLoad` باز هم «بارگذاری شد» می‌گفت، عکسِ 📸 از صفحهٔ خطا گرفته می‌شد و ضبطِ «داخلِ پروژه» همان را ضبط
  می‌کرد و هیچ تعاملی نمی‌رسید. همین «به‌روزرسانیِ بدترکننده» است؛ کدِ ضبط از ۲۰۲۶-۰۶-۰۵ عملاً تغییر نکرده بود.
- **[DECISION]** «بلیتِ پیش‌نمایش» به‌جای گذاشتنِ توکنِ نشست در URL (که به جاوااسکریپتِ صفحهٔ هدف و لاگ‌ها نشت می‌کرد): HMAC با کلیدِ امضای نشست،
  بسته به **یک** پروژه، ۳۰ دقیقه، در کوکیِ `pm_preview` با `path` = پیشوندِ پروکسیِ همان پروژه؛ دیوار فقط GET/HEAD ِ همان مسیر را با بلیتِ معتبر
  می‌پذیرد (`core/auth.preview_allowed`). مسیرِ عمومیِ تازه‌ای به `PUBLIC` اضافه نشد (قاعدهٔ ۴: دلیل همین بند).
- **[CHANGE]** بک‌اند: `core/auth.py` (`preview_ticket`/`preview_ticket_ok`/`preview_allowed` + یک شرط در `AuthWall`)، `POST /api/auth/preview-ticket`
  (پشتِ دیوار)، `inspector_recording_processor.extract_keyframes_from_video` (ffmpeg، وقتی `frames/` خالی است — تحلیلِ تصویریِ حالتِ «داخلِ پروژه» و
  ویدیوهای بلندِ «آزاد» که قبلاً هرگز انجام نمی‌شد). فرانت: `lib/previewTicket.ts` (کوکی + تمدید در ⅔ عمر)، `projects/[id]/page.tsx` (بلیت پیش از
  iframe؛ **خودترمیمی**: `onLoad` محتوای واقعی را می‌بیند — خطای ورود ⇒ تمدیدِ بلیت و بارگذاریِ دوباره، خطای دیگر ⇒ حالتِ قرمز؛ پرامپتِ ضبط در کادرِ چت)،
  `InspectorRecordingPanel.tsx` (فاز در ref ⇒ توقفِ خودکار با Stop sharing/۶۰ دقیقه کار می‌کند؛ هر تکه ۳ بار تلاش و پیش از `/stop` منتظرِ پایانِ
  ضبط‌کننده‌ها و همهٔ آپلودها، نه ۱٫۵ ثانیهٔ ثابت؛ اگر `/stop` تایم‌اوت شد پیگیریِ نتیجه؛ خطا/هشدارِ ارسال نمایش داده می‌شود)، `InspectorBridge.tsx`
  (`navigate` فقط http(s) — سوکتِ پل احرازِ هویت ندارد).
- **[VERIFY]** `test_preview_ticket.py` (۳: بلیت بسته به پروژه/انقضا، فقط GET ِ همان پروکسی، و end-to-end با خودِ `AuthWall`: بی‌کوکی 401، با کوکی 200،
  پروژهٔ دیگر و API ِ دیگر 401)؛ `test_recording_keyframes.py` (۲، با webm ِ ساخته‌شده با ffmpeg)؛ ۳۱ تستِ ضبط سبز؛ pytest ۷۴۷؛ build سبز.
- **[TODO]** حالتِ C ِ پیشنهادی (اسکرینِ سمتِ سرور با Playwright برای سایت‌هایی که پروکسی برایشان کار نمی‌کند: chunk های پویای Next، POST ها)، بستنِ
  سوکتِ پل با بلیت، تبدیلِ ویدیو به MP4 برای تلگرام، بردنِ ضبط‌ها به گوگل درایو، ماندگاریِ جلسه‌های ضبط پس از ری‌استارت.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build (بی‌کلیدِ واقعی؛ دیوار با AuthWall ِ واقعی در تست)

## 2026-11-15 (۱۱) — بند ۱۲-ب: چتِ «بازرس ویژه» با مدل‌های ضعیف

- **[FINDING]** (بازبینیِ چت، تأییدشده در کد) مهم‌ترین علتِ ضعف: `read_file` هر فایل را در ۱۸٬۰۰۰ نویسه می‌بُرید (≈ ۴۰۰ خطِ اول؛ فایل‌های داغِ همین مخزن
  ~۱۸٬۰۰۰ خط‌اند) و راهی برای خواندنِ بقیه، جست‌وجو یا دیدنِ نقشهٔ فایل نبود؛ `submit_action_plan` هر `find` ی را می‌پذیرفت ⇒ مدل `find` را از کدی که
  ندیده بود حدس می‌زد و مرحلهٔ اعمال با تطبیقِ فازیِ ۸۵٪ گاهی بلوکِ اشتباه را جایگزین می‌کرد. مسیرِ تک‌مرحله‌ای هم یک ویرگولِ اضافه یا خطِ خامِ داخلِ رشته را
  با `json.loads` ِ سخت‌گیر رد و کلِ پلان را گم می‌کرد. موارد دیگرِ گزارش (پرامپتِ ~۳۳ هزار نویسه‌ای، تناقض‌های دستور، انتخابِ مدل بر اساسِ «پرکاربرد»، حافظهٔ
  بینِ نوبت‌ها، بازبینِ کم‌دید) در [TODO] زیر — رفتارِ کلی را عوض می‌کنند و گام‌به‌گام باید رفت.
- **[CHANGE]** `services/inspector_code_tools.py` (توابعِ خالص: بازهٔ شماره‌دار، نقشهٔ فایل برای Python/TS/Markdown، جست‌وجو، سنجشِ `find` و نزدیک‌ترین
  متنِ واقعی)؛ `inspector_agent.py`: `read_file` با `start_line`/`end_line`؛ فایلِ بزرگ ⇒ نقشهٔ کامل + ۲۲۰ خطِ اول + راهنما (نه برشِ بی‌صدا)؛ ابزارهای
  تازهٔ `search_code` و `file_outline`؛ `submit_action_plan` تا ۲ بار با فهرستِ find های ناموجود و نزدیک‌ترین متن برگردانده می‌شود (`INSPECTOR_VERIFY_FIND=0`
  خاموشش می‌کند). `render_logs.py`: `_lenient_json` برای همهٔ بلوک‌های ```json و حصارِ بی‌خطِ‌تازه.
- **[VERIFY]** `test_inspector_code_tools.py` (۶ تست، از جمله حلقهٔ واقعیِ عامل با یک «مدلِ ضعیفِ» برنامه‌ریزی‌شده: find ِ اشتباه رد ⇒ خواندنِ بازه ⇒ پلانِ درست
  پذیرفته؛ فایلِ ۳٬۰۰۸ خطی با نقشه برگشت)؛ pytest ۷۵۳ سبز.
- **[TODO]** (از بازبینی، به ترتیبِ کم‌خطر) نقشهٔ کاملِ مخزن با نماد برای انتخابِ فایل (نه فقط ۵۰۰ نامِ اول)؛ پرامپتِ کوتاه و بی‌تناقض برای مدل‌های کم‌ظرفیت
  (پشتِ تنظیم)؛ فشرده‌سازیِ تاریخچهٔ حلقه؛ بازبین با متنِ اصلی؛ انتخابِ مدل بر اساسِ موفقیت؛ حافظهٔ جلسه؛ حالتِ Cloud Code که پلان را دور می‌ریزد؛ ردِ اعمالِ جزئی/فازی.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest (با حلقهٔ عاملِ واقعی و مدلِ ساختگی)

## 2026-11-15 (۱۲) — بند ۱۲-ج: «عاملِ مرورگر» ِ بازرس ویژه (موس در دستِ مدل)

- **[FINDING]** (بازبینیِ عاملِ مرورگر) قطعه‌ها وجود داشت ولی ناقص: `browser_automation.py` (عاملِ بینایی ۲۰۲۶-۰۲، فقط مدل‌های تصویری، بی‌مرزِ دامنه،
  بی‌تأیید، بی‌تست، هر جلسه یک Chromium ِ جدا و نشتِ درایور)، `/inspector/ai-interact` یک درخواستِ مسدودکنندهٔ طولانی که فقط آدرسِ نهایی را به iframe
  می‌داد؛ `verify_runtime/browser_pool.py` پایهٔ درست (یک Chromium ِ مشترک، بستن پس از بیکاری).
- **[DECISION]** ماژولِ تازه و جدا (`services/browser_agent.py`) روی همان `browser_pool`، بی‌دست‌زدن به مسیرهای قدیمی (هیچ قابلیتی حذف نشد). برای مدل‌های
  ضعیف: مشاهدهٔ متنیِ فشرده (فهرستِ شماره‌دارِ عناصر با نقش/نام/وضعیت، متنِ قابِ دید؛ ≤۸۰ عنصر) + در صورتِ بینایی، عکس؛ یک کنشِ JSON ِ کوچک در هر گام
  با سه مثال؛ پارسِ بخشنده (حصار، تک‌کوتیشن، ویرگولِ اضافه)؛ یک بار تلاشِ ترمیم با خطای دقیق؛ تشخیصِ «گیر کرد». ایمنی **در سرور**: `context.route` هر
  میزبانِ بیرون از فهرست را قطع می‌کند؛ کلیکِ ثبت/ارسال/حذف/پرداخت و تایپ در فیلدِ رمز منتظرِ «اجازه» (۱۰ دقیقه)؛ رمز فقط `secret_ref` = `WATCHED_AUTH_*`
  و هرگز به مدل یا لاگ نمی‌رسد؛ متنِ صفحه «داده است نه دستور»؛ یک اجرا در هر زمان (۵۱۲MB)، ≤۴۰ گام، ۸ دقیقه، ۲۰ث برای هر کنش؛ عکس‌ها در `/tmp`، لاگِ
  متنی در `storage/browser_agent` (سقفِ ۲۰۰). پیگیری با polling (نه یک درخواستِ طولانی که لبهٔ Render قطعش می‌کند).
- **[CHANGE]** `services/browser_agent.py`، `api/routes/browser_agent.py` (`/api/inspector-agent/{models,runs,runs/{id},runs/{id}/reply,cancel,shots}`؛
  پشتِ دیوار؛ `BROWSER_AGENT_ENABLED=0` خاموش می‌کند)، `browser_pool.py` (`CHROMIUM_EXECUTABLE` ِ اختیاری و `--disable-dev-shm-usage`)،
  `components/BrowserAgentPanel.tsx` (کار، نشانی، سایت‌های مجاز، مدل با نشانِ 👁/📝، عکسِ زندهٔ هر گام، خطِ زمانِ گام‌ها، اجازه/رد، پاسخ به پرسش، توقف،
  گزارش به چتِ بازرس، دانلودِ .md)، دکمهٔ «🖱 عامل» کنارِ دکمهٔ ضبط در `projects/[id]/page.tsx`.
- **[VERIFY]** `test_browser_agent.py` (۵ تست با Chromium ِ واقعی و صفحهٔ محلی و یک «مدلِ ضعیفِ» برنامه‌ریزی‌شده که فقط متنِ مشاهده را می‌خواند: پرکردنِ
  ایمیل/انتخابِ پلن/تیک با JSON ِ نامرتب، توقف برای اجازه پیش از «ثبت» و نتیجهٔ واقعیِ فرم؛ مسدود شدنِ `evil.example`؛ دو پاسخِ نامعتبر ⇒ ناموفق؛ «گیر کرد»؛
  و سرتاسری از API روی pool ِ مشترک تا عکسِ گام)؛ pytest ۷۵۸ سبز؛ build سبز.
- **[TODO]** کیفیت با مدل‌های واقعی (کلیدِ API لازم است) با همین صفحه‌های آزمون سنجیده شود؛ اتصالِ اختیاری به جلسهٔ ضبط برای ساختِ ویدیو از گام‌ها؛ ورودِ خودکار
  با Auth Recipe ِ پروژه (`auth_runner`).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest با Chromium ِ واقعی + next build

## 2026-11-15 (۱۳) — بند ۱۲-د: پنج فراخوانیِ بی‌مسیرِ صفحهٔ پروژه؛ قفلِ «سیم‌کشیِ» فرانت↔بک‌اند در ارسالِ خودکار

- **[FINDING]** (`scripts/check_frontend_api.py` + بازبینِ چت، تأییدشده) در `projects/[id]/page.tsx` پنج دکمه/بارگذاری به مسیری می‌رفتند که هرگز در بک‌اند
  نبوده (`git -S` هیچ): فهرستِ فایل‌ها و خواندنِ فایل برای پروژه‌های موتور خالق (`/api/projects/{id}/files…`)، «Deploy» (`/deploy/render`)، «تولیدِ فایل‌های
  بیشتر» (`/api/creator/projects/{id}/generate`) و `validateHealthAnalysis` (کدِ بی‌فراخوان).
- **[CHANGE]** به مسیرهای واقعیِ `/api/simple/projects/{id}/…` (`files`، `files/{path}` با کدگذاریِ هر بخش، `deploy` با نمایشِ `url` و حالتِ «اول به GitHub
  ببرید»، `generate-more` با پرسیدنِ مسیرِ فایل‌ها) و `/health/validate-reports`. `check_frontend_api.py`: فهرستِ ۸ مثبتِ کاذبِ دستی‌بررسی‌شده.
- **[CHANGE]** `scripts/ship.sh` اکنون `check_frontend_api.py` را اجرا می‌کند (و `AGENTS.md` آن را نام می‌برد) ⇒ هر تغییرِ آینده‌ای که صفحه‌ای را به مسیرِ
  ناموجود یا متدِ اشتباه وصل کند، ارسال نمی‌شود — پاسخِ مستقیم به خواستِ مالک «سیم‌کشی‌ها به هم نخورد».
- **[VERIFY]** کلِ فرانت: ۳۹۸ فراخوانیِ متمایز، ۷۵۶ مسیرِ بک‌اند، **۰ بی‌مسیر**؛ build و pytest ۷۵۸ سبز؛ دروازهٔ مستندات سبز.
- **[OWNER]** بند ۱۲ و با آن کلِ طرحِ ۱۲ بندی انجام و ارسال شد؛ کارهای بازِ نیازمندِ تصمیمِ مالک: [OVERSIGHT.md §۱۲](handbook/OVERSIGHT.md) و TODO های (۱۰) تا (۱۲).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · check_frontend_api (۰ بی‌مسیر) + pytest + next build

## 2026-11-15 (۱۴) — تصمیم‌های مالک برای ایرادهای بازِ «اتاق فرمان» (دستهٔ ۱)

- **[OWNER]** «اون ۴ موردی که گفتی تصمیمِ منه نمی‌فهمم باید چی کار کنم — دقیق و خلاصه بگو یا خودت بهترین رو طبقِ خواسته‌های قبلی انجام بده؛
  ایرادهای بازِ اتاق فرمان و سایرِ قسمت‌ها را هم انجام بده.»
- **[DECISION]** (۱) دیسک: بایگانی در درایو سپس پاک‌سازی، بی‌پاک‌کردنِ دادهٔ بی‌بایگانی (قاعدهٔ ۳ و ۶) — دستهٔ بعد. (۲) فقط تأییدکنندهٔ مستقل «انجام‌شده»
  می‌گوید. (۳) تأییدِ سخت‌گیرتر. (۴) کلیکِ صریحِ مالک = اجازه؛ قاعدهٔ «اجرای خودکار خاموش ⇒ هیچ تغییری در GitHub» فقط برای کارِ **خودکار** است.
- **[CHANGE]** `prompt_github_sync._resolve_repo_and_branch(explicit=)`؛ `claude_runner_bootstrap` (نصب/حذف/تعمیر/dispatch صریح؛ dispatch با شاخهٔ مخزن؛ MASTER_PROMPT
  به شاخهٔ checkout‌شده push می‌کند)؛ `external_prompts` (TO-DO صریح؛ failed/abandoned از `/next` بیرون)؛ `oversight_service` (`run_task` هرگز done نمی‌زند؛ شمارهٔ
  دورِ auto-loop وقتی runner خاموش است؛ `created_at` در فهرستِ مخازن؛ اسکنِ اولِ مخزنِ تازه ~۱ ساعت بعد)؛ `oversight_verifier` (`_enough_real_passes`، شرطِ
  پوششِ v6)؛ `api_probe` (فقط خواندن مگر `RUNTIME_VERIFY_ALLOW_WRITES=1`).
- **[VERIFY]** `test_owner_decisions_2026_11_15.py` (۴)، آزمونِ پیش‌فرضِ «POST روی production رد» در `test_runtime_verify_real_servers.py`، تستِ نگهبانِ قدیمیِ شمارهٔ دور
  دقیق‌تر شد (مسیرِ runner همچنان قفل)؛ pytest ۷۶۳ سبز. وضعیتِ هر بند: `docs/handbook/OVERSIGHT.md` «به‌روزرسانیِ ۲۰۲۶-۱۱-۱۵ (ب)».

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest

## 2026-11-15 (۱۵) — ایرادهای بازِ «اتاق فرمان» (دستهٔ ۲): دیسک، اسکن، تکراری‌یابی، مستندات

- **[DECISION]** (تصمیمِ ۱ ِ مالک) دیسکِ ۱ گیگ: «اول بایگانی در گوگل درایو، بعد پاک‌سازی»؛ بی‌درایو هیچ چیز پاک نمی‌شود (قاعده‌های ۳ و ۶)؛ فقط کشِ بازسازی‌پذیر
  (`full_text_cache` ِ استخراج که کپیِ تکه‌های خودش است) در جا حذف می‌شود.
- **[CHANGE]** `services/disk_janitor.py` (+ `GET /api/oversight/disk`، `POST /api/oversight/disk/janitor`، اجرای ۶ساعته در زمان‌بند، رویدادِ تلگرامِ `disk_alert` در
  بک‌اند و تنظیماتِ اعلان، کارتِ «دیسکِ سرور» و نوارِ هشدار در خانه)؛ `oversight_service._write_json`: JSON ِ فشرده و ثبتِ خطای نوشتن (`last_write_error`) به‌جای بلعیدن.
- **[CHANGE]** اسکنِ عمیق: `run_deep_scan` یک اسکن برای هر پروژه (`ScanAlreadyRunning`) و سقفِ `DEEP_SCAN_TIMEOUT_MIN` (۶۰)؛ زمان‌بند آن را در پس‌زمینه اجرا
  می‌کند (`_spawn_bg`، `_scheduled_scan`) و نوبتِ بعد را از آغاز رزرو می‌کند؛ `POST /scan/{id}/deep` هنگامِ اسکنِ در جریان ۴۰۹ می‌دهد.
- **[CHANGE]** تکراری‌یابی: تطابقِ «هم‌نوع + هم‌فایل» شباهتِ عنوان (≥۰٫۳۵) هم می‌خواهد؛ تسک‌های لغوشده/آرشیوِ نیمه‌تمام «شناخته‌شده» حساب می‌شوند؛ بررسی پیش از
  فراخوانیِ چک‌لیستِ AI؛ اسکنِ سریع هم تکراری‌یابی گرفت.
- **[CHANGE]** بنرِ اصلاح بالای README/ARCHITECTURE/ROADMAP/AUDIT_REPORT/SYSTEM_REPORT (متنِ قدیم دست‌نخورده).
- **[VERIFY]** `test_disk_janitor.py` (۴: بی‌درایو هیچ حذفی؛ با درایو بایگانی‌سپس‌حذف و نگه‌داشتنِ تازه‌ها؛ آپلودِ ناموفق فایل را نگه می‌دارد؛ گزارشِ خطای نوشتن)، دو تستِ
  تازه در `test_oversight_audit_fixes_2026_11_15.py` (یک اسکن برای هر پروژه + سقفِ زمان؛ تکراری‌یابی)؛ pytest ۷۶۹ سبز؛ build سبز.
- **[TODO]** بایگانیِ گزارش‌های بسیار قدیمیِ `reports.json` به درایو وقتی بزرگ شد (فعلاً هشدار می‌دهد)؛ نوشتنِ کاملاً غیرهمگامِ `tasks.json`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build

## 2026-11-15 (۱۶) — «بازرس ویژه» (دستهٔ ۳): ویدیوی تلگرام، امنیتِ سوکتِ پل، Cloud Code، اعمالِ نیمه‌کاره

- **[FINDING]** (TODO های (۱۰) تا (۱۲)) webm ِ MediaRecorder در تلگرام پخش نمی‌شد و برشِ بایتیِ ۴۵MB بخش‌های ۲ به بعد را خراب می‌کرد؛ سمتِ «inspector» ِ سوکتِ
  `/api/render/ws/bridge/{project}` بی‌احراز بود (دیوارِ ورود WebSocket را نمی‌بیند) و هر کس نامِ کانال را داشت می‌توانست به صفحه‌های واردشدهٔ مالک فرمانِ کلیک/ناوبری
  بفرستد؛ `chat-cloud-code` پلانِ ثبت‌شده را دور می‌ریخت (callback نداشت) و شاخه را `main` فرض می‌کرد؛ `apply-action` فایلی را که بخش‌هایش نیمه جور شده بود commit می‌کرد.
- **[CHANGE]** `inspector_recording_finalize.webm_to_mp4_parts` (H.264/AAC، faststart، تقسیمِ زمانی) و `webm_audio_to_m4a` (بازگشت به مسیرِ قبلی اگر ffmpeg شکست خورد)؛
  `render_logs` سوکتِ پل: ثبتِ «inspector» با `preview_ticket` (پیام یا `?ticket=`)، «bridge» بی‌تغییر؛ فرانت: `getPreviewTicket` و ارسالِ بلیت در register؛
  `chat-cloud-code`: شاخهٔ پیش‌فرضِ واقعی از GitHub، `on_submit_action_plan` و رویدادِ SSE ِ `action_plan` ⇐ دکمهٔ اعمال؛ `apply-action`: ردِ اعمالِ ناقص
  (`INSPECTOR_ALLOW_PARTIAL_APPLY=1` برای اجازه) با پیامِ روشن.
- **[VERIFY]** `test_recording_keyframes.py` (+۲: MP4 و m4a با ffmpeg ِ واقعی)، `test_preview_ticket.py` (+۱: سوکت با روترِ واقعی — بی‌بلیت رد، با بلیت پذیرفته، bridge
  بی‌تغییر)؛ pytest ۷۷۲ سبز؛ build سبز.
- **[TODO]** ماندگاریِ جلسه‌های ضبط پس از ری‌استارت؛ بردنِ ویدیوی نهایی به گوگل درایو؛ حالتِ اسکرینِ سمتِ سرور برای سایت‌هایی که پروکسی را نمی‌پذیرند؛ ورودِ خودکارِ
  عاملِ مرورگر با Auth Recipe.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest (ffmpeg و WebSocket ِ واقعی) + next build

## 2026-11-15 (۱۷) — «بازرس ویژه» (دستهٔ ۴): اسکرینِ خودترمیم با «نمای سرور»، ورودِ خودکارِ عامل، ضبط به درایو، انتخابِ مدل

- **[CHANGE]** `GET /api/inspector-agent/snapshot` (عکسِ JPEG ِ یک نشانیِ http(s) از Chromium ِ مشترکِ سرور؛ فقط خواندن؛ یکی‌یکی) و `components/ServerScreen.tsx`:
  وقتی iframe ِ کنارِ چت خطا می‌دهد **یا ۵ ثانیه پس از بار شدن خالی می‌ماند** (chunk های پویای Next از پروکسی نمی‌رسند)، به‌جای کادرِ قرمز «نمای سرور» با تصویرِ زندهٔ
  همان صفحه نشان داده می‌شود و هر دقیقه (و با دکمه) iframe دوباره با بلیتِ تازه امتحان می‌شود — همان «خودکار خودش را اصلاح کند» ِ مالک.
- **[CHANGE]** عاملِ مرورگر: `login_state_for` — اگر پروژه‌ای در اتاق فرمان با همان سایت Auth Recipe داشته باشد، اجرا با نشستِ واردشدهٔ آن آغاز می‌شود (`auth_runner`؛ رمزها
  فقط از `WATCHED_AUTH_*`)؛ تیکِ «اول وارد شو» در پنل (پیش‌فرض روشن).
- **[CHANGE]** ضبط: `_archive_recording_to_drive` — ویدیو/صدا/پرامپتِ نهایی در «project-management/ضبط‌های بازرس/<تاریخ>_<جلسه>/» (اگر درایو وصل است) و پیوندش در
  کپشنِ تلگرام و نتیجه (قاعدهٔ ۶)؛ پنل: 404 ِ «session» ⇒ «جلسه با به‌روزرسانی/ری‌استارتِ سرور از دست رفت — دوباره ضبط کنید».
- **[CHANGE]** چت: `_smart_select_model` مدل‌های آرشیو را با نرخِ موفقیتِ هموارشده (`backend_verified`) مرتب می‌کند، نه تعدادِ استفاده.
- **[VERIFY]** `test_browser_agent.py` (+۱: نمای سرور با Chromium ِ واقعی؛ `file://` رد)؛ pytest ۷۷۳ سبز؛ build سبز.
- **[TODO]** (تصمیمِ آگاهانه، نه فراموشی) پیش‌فرض‌های «پیکربندی» در «مدل‌ها و تنظیمات» به `ai_manager` وصل نشد: هر فراخواننده مقدارِ خودش را می‌فرستد و تغییرِ سراسری
  رفتارِ همهٔ مدل‌ها را عوض می‌کند — برچسبِ روشن روی همان تب هست. کوتاه‌کردنِ پرامپتِ ~۳۳ هزار نویسه‌ایِ چت برای مدل‌های کم‌ظرفیت و نقشهٔ کاملِ مخزن گامِ بعدِ کیفیتِ چت‌اند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest (Chromium ِ واقعی) + next build

## 2026-11-15 (۱۸) — ده ایرادِ کوچک‌ترِ صفحهٔ «اتاق فرمان» (بازبینیِ فرانت، موارد ۷ تا ۲۰)

- **[CHANGE]** `oversight/page.tsx`: `consumeSSEStream` پاسخِ JSON (ردِ «پروژه یافت نشد»/«review gate» با ۲۰۰) را به‌صورتِ خطای واقعی نشان می‌دهد به‌جای «PR ساخته نشد»؛
  جست‌وجوی گزارش‌ها روی `project_full_name`/`done_parts`/`remaining_parts`/`next_actions`/`raw_response`/`model_id`؛ «از تاریخ» با مقایسهٔ زمان (نه رشته) و «تا تاریخ»
  شاملِ کلِ روز؛ کلیدِ «auto-loop eligible» شاخه گرفت؛ `verifyTaskNow` حالتِ `verify_mode` ِ پروژه را رعایت می‌کند؛ `onReplaced` وضعیتِ runner را در فهرستِ صفحه نگه
  می‌دارد؛ interval های bulk-verify و backfill هنگامِ بسته شدن پاک می‌شوند؛ پس از ادغام، شناسهٔ پیش‌نویس تازه و مدلِ موقت برگردانده می‌شود؛ متن‌های ناهمخوان اصلاح.
  `ExtractedFilesPanel.tsx`: وضعیتِ بارگذاری برای هر فایل (خطا / بی‌متن به‌جای «بارگذاری» ِ ابدی). `tailwind.config.js`: safelist ِ کلاس‌های پویای دکمه‌های تنظیمات.
- **[VERIFY]** build سبز؛ Playwright محلی: هر ۵ تبِ اتاق فرمان و خانه بی‌خطای کنسول/شبکه؛ `GET /api/oversight/disk` پاسخ داد؛ pytest ۷۷۳ سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · next build + Playwright محلی + pytest

## 2026-11-15 (۱۹) — آخرین دستهٔ ایرادهای تأییدشده (اتاق فرمان و بخش‌های دیگر) + پاسخ به «چهار تصمیم»

- **[OWNER]** «اون ۴ موردی که گفتی تصمیمِ منه نمی‌فهمم … یا خودت بهترین رو طبقِ خواسته‌های قبلی انجام بده؛ ایرادهای بازِ اتاق فرمان و سایر قسمت‌ها رو هم انجام بده».
- **[DECISION]** چهار تصمیم را خودم گرفتم (ورودیِ ۱۵-۱۱ در کامیتِ 67130a68): اجرای خودکار فقط با اجازهٔ صریح، تسکِ اجراشده «منتظرِ بازبینی» نه «انجام‌شده»،
  probe های تأیید فقط خواندنی، و شاخهٔ کاری به‌جای main — همه در جهتِ «با احتیاط» و «هیچ قابلیتی حذف نشود».
- **[CHANGE]** `oversight_upload_session.py`: بررسیِ offset/اندازهٔ تکه داخلِ قفلِ همان نشست (دو تکهٔ هم‌زمان دیگر هر دو نمی‌گذرند).
- **[CHANGE]** `oversight_model_temp_activate.py`: موقتاً روشن‌شدن فقط وقتی «موقت» ثبت می‌شود که مدل از قبل خاموش بوده؛ پاک‌سازیِ هنگامِ راه‌اندازی مدل را واقعاً خاموش می‌کند.
- **[CHANGE]** `verify_runtime/storage.resolve_evidence_file`: `task_id`/`run_id` فقط `[A-Za-z0-9_.-]` و بی «..» (قبلاً فقط `rel_path` بررسی می‌شد).
- **[CHANGE]** `routes/oversight.py`: `_clamp_intervals` — `interval_hours`/`scan_interval_hours`/`verify_interval_hours` ِ صفر/منفی/NaN ⇒ ۰٫۲۵ (هم پروژه هم تنظیماتِ کلی)؛
  `start_bulk_verify` پرچمِ running را پیش از ساختنِ task می‌گذارد (finally ِ اجرا همیشه پاکش می‌کند).
- **[CHANGE]** `backend_log_probe._fetch_relevant_logs(project_urls=…)` + `_service_ids_for_urls`: نشانیِ فرانت/بک‌اند ⇒ سرویس‌های Render (با `service_url` یا نامِ زیردامنهٔ
  onrender.com) ⇒ فقط لاگِ همان‌ها؛ نشانیِ ناشناخته ⇒ هیچ. فراخواننده‌ها: probe ِ تأیید، `runtime_discovery`، تحلیلِ اثربخشیِ اسکنِ عمیق. بدونِ نشانی رفتارِ قبلی.
- **[VERIFY]** `tests/test_oversight_small_fixes_2026_11_15.py` (۴ تست، SQLite ِ واقعی برای لاگ‌ها)؛ pytest ۷۷۷ سبز.
- **[TODO]** (اختیاری، ثبت‌شده) بایگانیِ `reports.json` ِ بزرگ در درایو؛ نوشتنِ کاملاً async ِ `tasks.json`؛ ماندگاریِ نشست‌های ضبط پس از ری‌استارت.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest

## 2026-11-15 (۲۰) — «موارد اختیاری»: ضبطی که با ری‌استارت گم نمی‌شود، بایگانیِ گزارش‌های قدیمی در درایو، نوشتنِ پس‌زمینهٔ tasks.json

- **[OWNER]** «موارد اختیاری ماند هر رو هم انجام بده».
- **[CHANGE]** ضبطِ بازرس — ادامه پس از دیپلوی/ری‌استارت: مرورگر هر تکهٔ صدا/ویدیو را (تا ۵۱۲ مگابایت) نگه می‌دارد؛ با «session_not_found»
  `POST /api/recording/inspector/{id}/resume` جلسه را **با همان شناسه** و طولِ واقعیِ ضبط دوباره می‌سازد و همهٔ تکه‌ها را دوباره می‌فرستد؛ ضبط ادامه
  می‌یابد. اگر سرور بینِ آخرین تکه و «پایان» ری‌استارت شد، همین کار پیش از stop انجام می‌شود؛ تکه‌هایی که ۳ تلاششان شکست خورده بود پیش از stop
  یک دورِ دیگر فرستاده می‌شوند. سرور هر seq را یک بار می‌شمارد و تکه‌های باقی‌مانده روی دیسک را هنگامِ بازسازی می‌شمارد؛ شناسهٔ غیرِ uuid رد می‌شود.
  (`inspector_recording_service.resume_session`، `InspectorRecordingPanel.tsx`). محدودیت: قاب‌های حالتِ A ِ polling که در لحظهٔ قطعی رسیدند جبران نمی‌شوند.
- **[CHANGE]** `services/reports_archive.py`: وقتی `reports.json` از ۵ مگابایت گذشت (`REPORTS_ARCHIVE_MIN_BYTES`)، گزارش‌های قدیمی‌تر از ۳۰ روز که آخرین گزارشِ
  تسکشان نیستند **کامل** در درایو («بایگانیِ سرور/reports/»، gzip) بایگانی و فقط **پس از تأییدِ درایو** فیلدهای سنگینشان (خروجیِ خام، شواهد، trace، probe ها،
  config) روی سرور خالی می‌شود؛ خودِ گزارش (وضعیت، بخش‌ها، گام‌های بعد، شناسنامه، خوانده/پرچم) و `archived_to` می‌ماند — هیچ داده‌ای حذف نشده.
  باز کردنِ گزارش (`GET /reports/{id}`، verify-trace) نسخهٔ کامل را خودکار از درایو برمی‌گرداند؛ پنجرهٔ «جزئیات گزارش» این را نشان می‌دهد. درایو وصل نباشد ⇒ هیچ.
  هر ۶ ساعت با پاک‌سازِ دیسک اجرا می‌شود.
- **[CHANGE]** `oversight_service._write_json_soon`: `tasks.json` و `reports.json` (۵۶ نقطهٔ ذخیره) در یک رشتهٔ پس‌زمینه نوشته می‌شوند — عکسِ داده روی همان
  حلقه گرفته می‌شود (`asdict` = کپیِ عمیق)، فقط json.dump/نوشتن/rename بیرون؛ برای هر فایل تازه‌ترین عکس برنده است و شمارهٔ ترتیب نمی‌گذارد نسخهٔ کهنه روی
  تازه بنشیند؛ در خاموش‌شدن `flush_pending_writes` منتظر می‌ماند. بیرونِ حلقه همان نوشتنِ همگام؛ `OVERSIGHT_SYNC_WRITES=1` = رفتارِ قبلی.
- **[VERIFY]** `tests/test_optional_items_2026_11_15.py` (۸ تست: بازسازیِ جلسه، شمارشِ یک‌باره، ردِ شناسهٔ بد، انتخاب و بایگانی و بازیابیِ گزارش، بی‌درایو بی‌کار،
  ترتیب و flush و نبستنِ حلقه)؛ آزمونِ واقعی: uvicorn ِ محلی، شروعِ ضبط ⇐ تکه ⇐ **کشتنِ سرور و راه‌اندازیِ دوباره** ⇐ ۴۰۴ ⇐ resume ⇐ تکه‌ها ⇐ وضعیت «recording»
  با طولِ درست؛ pytest ۷۸۵ سبز؛ next build سبز.
- **[TODO]** (کیفیت، نه ایراد) کوتاه‌کردنِ پرامپتِ بزرگِ چتِ بازرس برای مدل‌های کم‌ظرفیت + نقشهٔ مخزن (WORKLOG ۱۷).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + uvicorn ِ محلی با ری‌استارتِ واقعی + next build

## 2026-11-15 (۲۱) — پرامپتِ فشرده برای مدل‌های ضعیف‌تر در چتِ «بازرس ویژه» + نقشهٔ واقعیِ مخزن

- **[OWNER]** «اونم انجام بده» (کوتاه‌کردنِ پرامپتِ چتِ بازرس برای مدل‌های کم‌ظرفیت — TODO ِ WORKLOG ۱۷).
- **[FINDING]** اندازه‌گیری: ۱۲ «دستورِ عمومیِ سیستم» به‌تنهایی ۲۴٬۹۶۴ نویسه‌اند (قاعدهٔ «ممنوعیتِ بازنویسیِ مخرب» ۸٬۶۰۸ و «قانونِ ابهام» ۶٬۱۵۶) و پرامپتِ
  سیستمیِ حالتِ عامل ~۹٬۱۰۰ نویسهٔ دیگر — جمعاً ~۳۴ هزار پیش از خواندنِ حتی یک فایل؛ نقشهٔ پروژه فقط «📁 پوشه (N فایل)» بود و مدل مسیرِ واقعی را حدس می‌زد.
- **[CHANGE]** `services/inspector_compact_prompt.py`: `is_compact_model` (پنجرهٔ زمینهٔ ≤ ۱۳۱k، نام‌های mini/flash/lite/…، یا خانوادهٔ غیرِ مرزی؛
  `INSPECTOR_COMPACT_PROMPT=1|0` برای اجبار)؛ `SHORT_RULES` — خلاصهٔ هر قاعده با حفظِ **تصمیم‌ها و قالب‌ها** (modify_sections، ask_user، render_actions،
  route_to، runtime.txt، user_clarification) ⇒ ۲٬۹۸۵ نویسه؛ قاعده‌ای که خلاصه ندارد کامل می‌ماند (هیچ قاعده‌ای بی‌صدا حذف نمی‌شود)؛ `build_repo_map` — نامِ
  واقعیِ فایل‌ها با اولویتِ پوشه‌های مرتبط با متنِ درخواست/لاگ، در بودجه؛ `agent_system_compact` — روشِ گام‌به‌گام + دفترچهٔ Render/Postgres فقط وقتی درخواست
  دربارهٔ deploy/پایگاه‌داده است (~۴٬۵۰۰ نویسه با همه‌چیز).
- **[CHANGE]** `render_logs.py` (smart-chat): تصمیم روی **مدلِ نهایی** (پس از مسیریابیِ فاز ۲) گرفته می‌شود؛ بلوک‌های بافتِ تسک/حافظه/آموزش جدا نگه داشته و برای
  مدلِ فشرده تا ۶٬۰۰۰ نویسه (بافتِ تسک اول است و می‌ماند)؛ رویدادِ پیشرفتِ «🪶 پرامپتِ فشرده … ⇐ …». نقشهٔ واقعیِ مخزن برای **همهٔ** مدل‌ها در حالتِ عامل
  جای خلاصهٔ پوشه‌ای را گرفت. مدل‌های قوی (Claude و …) همان متنِ کامل را می‌گیرند؛ پنلِ «دستورات عمومی» دست نخورد.
- **[VERIFY]** `tests/test_inspector_compact_prompt.py` (۶ تست: پوششِ همهٔ قاعده‌ها، قالب‌های حیاتی در متنِ کوتاه، انتخابِ مدل، نقشه، Render ِ شرطی، سیم‌کشی)؛
  pytest سبز. آزمونِ با مدلِ واقعی انجام نشد (کلیدِ مدل در این محیط نیست) — رویدادِ «🪶» در چت نشان می‌دهد کدام مدل فشرده گرفته.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest

## 2026-11-15 (۲۲) — «مدل‌ها همه رفتند»: یافتنِ علت و توقفِ خاموش‌شدنِ خودکارِ مدل‌ها

- **[OWNER]** «مدل‌های داخلِ سیستم و پروژه چی شد؟ گویا همه‌شون رفتن اما کجا؟ مگه تو رندر ثبت نشدن؟»
- **[FINDING]** کلیدها سرِ جایشان‌اند: در Render برای OpenAI، Claude، Gemini، DeepSeek، Perplexity کلید هست و هنگامِ راه‌اندازی هر ۵ سرویس «initialized» می‌شوند
  (لاگِ ۱۵-۱۱ ساعتِ ۱۴:۰۲). ولی از ۲۰۲۶-۱۱-۱۳ لاگ پر از «No available models for fallback» است ⇒ مدل‌ها در **تنظیماتِ پایگاه‌داده خاموش** شده‌اند (`ModelSettings.enabled=0`).
- **[FINDING]** علت: `temp_revert_model` (فعال‌سازیِ موقتِ مدل برای کارهای اتاق فرمان) وقتی سابقهٔ «حالتِ اولیه» را نداشت (ری‌استارت بینِ فعال‌سازی و بازگردانی، یا
  بازگردانیِ دوباره) فرض می‌کرد «قبلاً خاموش بوده» و مدل را **خاموش** می‌کرد — حتی مدلی که مالک خودش روشن کرده بود؛ هر بار یکی، تا همه رفتند. اصلاحِ امروزِ من
  (۱۹) هم در پاک‌سازیِ هنگامِ راه‌اندازی مدل‌های پرچم‌دار را خاموش می‌کرد، در حالی که کدِ قدیمی و `inspector_roles` این پرچم را روی مدل‌های از قبل روشن هم می‌گذاشتند — آن هم برگردانده شد.
- **[CHANGE]** `oversight_model_temp_activate.temp_revert_model`: بی‌سابقه ⇒ هیچ تغییری. `cleanup_stale_temp_activations_on_boot`: فقط پرچم پاک می‌شود، `enabled` نه.
  `inspector_roles`: مدلِ از قبل روشن «موقت» علامت نمی‌خورد.
- **[VERIFY]** `tests/test_models_never_switched_off_blindly.py` (۳ تست).
- **[OWNER-ACTION]** مدل‌هایی که خاموش شده‌اند خودکار روشن نمی‌شوند (نمی‌دانم کدام را شما روشن خواسته بودید و روشن‌کردنِ همه هزینه دارد): «مدل‌ها و تنظیمات» ⇐ تبِ «مدل‌ها» ⇐ روشن کنید.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + لاگ‌های Render

## 2026-11-15 (۲۳) — بازبینیِ فوق‌العاده عمیقِ کارتِ پروژه‌ها در «اتاق فرمان» + جعبهٔ جدا برای هر پروژه + وارسیِ دوبارهٔ ۱۲ بند

- **[OWNER]** «همهٔ زیر و بم از درشت تا ریزترین کارهای این قسمت‌ها و ارتباطات و سیم‌کشی‌ها و ریزتنظیمات رو بفهمی و فلسفه‌ش رو دربیاری … خطاها چیه …
  اسکن دوره‌ای … فولدر TO-DO … مدل‌ها از طریقِ گیت‌هاب و اشتراکِ کلاد … تداخل با سشن‌ها … مرزِ دو پروژه مشخص نیست، تو یه باکسِ مشخص‌تر …
  ۱۲ بندِ ابتدایی رو بازبینی کن».
- **[FINDING]** پنج بازبینِ مستقل (فقط‌خواندنی؛ کد + لاگ‌های Render + اجرای محلی): (۱) از ۱۱ آبان هر ۲۰ اسکنِ هفتگی بی‌مدل اجرا شد ولی «۱۲/۱۲ موفق»
  ثبت، به تلگرام فرستاده و برنامهٔ بعدی یک هفته عقب رفت؛ (۲) هر ۲۰ verify از ۹ آبان شکست خورد و تسک‌ها در «error» ماندند (زمان‌بند هرگز سراغشان نمی‌رفت)؛
  (۳) verify ِ زمان‌بندی‌شده پیشنهادهای تأییدنشدهٔ اسکن را «pending» (قابلِ اجرا) می‌کرد؛ (۴) workflow ِ کهنهٔ Claude Runner در **همین مخزن** فعال و قابلِ اجرا
  بود و مستقیم روی main (= production) push می‌کرد؛ (۵) کلیدِ اصلیِ سرور (`EXTERNAL_TOOL_TOKEN`) در secret ِ مخازنِ پروژه‌ها کپی می‌شد؛ (۶) فایلِ TO-DO از مسیرهای خودکار
  بی‌اجازه روی main ِ مخزنِ پروژه کامیت می‌شد؛ (۷) «زمان‌بندی فعال» verify را متوقف نمی‌کرد؛ (۸) هر ویرایشِ یادداشت/برچسب «بعدی» را یک بازهٔ کامل عقب می‌برد؛
  (۹) اسلایدرِ وزن‌ها تا ۲۰ PATCH در هر کشیدن؛ ورودی‌های عددی «24/168» را برمی‌گرداندند و «96» ⇒ «2496»؛ (۱۰) دو کلیدِ بی‌اثر (cleanup، صدای auto-task)؛
  (۱۱) چند راهنما دروغ می‌گفتند (assist، auto via PR، allow_push، fast ~۵ ثانیه، عمقِ اسکن)؛ (۱۲) v6 می‌توانست «not_done» را با grep «done» کند و مرحلهٔ مدلِ قوی‌اش
  با ImportError همیشه بی‌اثر بود؛ (۱۳) پروب‌های UI روی سایتِ زنده می‌توانستند فرم ارسال کنند. ۱۲ بند: ۱۱ کامل، بازرسِ ویژه دو ایراد (پهنای صفحه، لینکِ ‎?tab=inspector).
- **[DECISION]** «با احتیاط»: اسکنِ بی‌مدل = شکست؛ اسکنِ خودکار مدلِ خاموش را روشن نمی‌کند؛ «زمان‌بندی فعال» = سوییچِ اصلیِ هر سه ساعت؛ ۰ = خاموش برای اسکن/verify؛
  runner پیش‌فرض شاخهٔ جدا + PR (push ِ مستقیم فقط با «اجازهٔ push»)؛ مخزنِ خودِ برنامه همیشه مستثنا؛ workflow ِ کهنه **قرنطینه** نه حذف.
- **[CHANGE]** بک‌اند: `oversight_deep_scan_service` (`ai_passes_ok`، `ScanNoModel`، `passes_total=len(enabled)`، اسکنِ موردی برنامه را عقب نمی‌برد، ری‌استارت ⇒ تلاش پس از ۱ ساعت)؛
  `oversight_service` (`_scheduled_scan` با `pick_scan_model` و back-off ۱/۶/۲۴ ساعت + `scan_fail_count` + تلگرامِ `scan_failed`؛ `_scheduled_verify` در پس‌زمینه؛ فیلترِ نامزدها؛
  «بعدی» فقط با تغییرِ زمان‌بندی؛ `last_run_at` فقط با اجرای واقعی؛ کلیدهای cleanup/صدا؛ بازتولید با cooldown و حفظِ ۵۰ نسخه)؛ `routes/oversight` (Literal و بازه‌ها، ۰=خاموش،
  مسابقهٔ Deep Scan)؛ `oversight_verifier` (v6 فقط از partial)؛ `iterative_orchestrator` (مرحلهٔ ۳ و `_model_available`)؛ `inspector_probe` (گام‌های تغییردهنده پشتِ پرچم)؛
  `core/auth` (`runner_token_for`)؛ `external_prompts` (کلیدِ runner، حالتِ PR ⇒ awaiting_review، TO-DO با دروازهٔ خودکار)؛ `claude_runner_bootstrap` (شاخه + PR،
  مسیرِ درستِ فایلِ تسک، کلیدِ محدود)؛ `prompt_github_sync` (`_SELF_REPOS`، `allow_excluded` فقط برای حذفِ نصب)؛ `render_logs` (قاعدهٔ یکسانِ «روشن بودنِ» مدل).
  فرانت: `oversight/page.tsx` (جعبهٔ هر پروژه: قابِ کامل، نوارِ رنگیِ لبهٔ آغاز، نوارِ عنوان، پانویسِ دکمه‌ها؛ سه خطِ دقیقِ زمان‌بندی؛ `NumField`؛ اسلایدرِ یک‌باره؛ پیامِ خطای ۴۲۲؛
  متن‌های درست)؛ `Layout.tsx` (`min-w-0`)؛ `projects/[id]` (لینکِ ‎?tab=inspector&session=)؛ خانه («مدل‌های روشن» به‌جای سرویس‌های کلیددار)؛ راهنما (مسیرِ واقعی).
  مخزن: `.github/workflows/claude-auto-task.yml` ⇐ `docs/quarantine/` (+ README).
- **[VERIFY]** `tests/test_oversight_owner_audit_2026_11_15.py` (۹ تست)؛ pytest ۸۰۳ سبز؛ next build سبز؛ Playwright محلی: دو پروژه در حالتِ روشن و تاریک (جعبه‌ها جدا، بی‌خطای کنسول)،
  ورودیِ عددی (۹۶ ذخیره شد، ‎-4 با پیام رد شد)، اسکنِ محلیِ بی‌GitHub «۱ شکستِ پیاپی · تلاشِ بعدی» نشان داد.
- **[OWNER-ACTION]** (۱) مدل‌ها را در «مدل‌ها و تنظیمات» ⇐ «🧠 مدل‌ها» ⇐ «مدیریت» روشن کنید (یکی‌یکی یا «✓ فعال کردن همه»)؛ (۲) در GitHub ِ project-management، secret های
  قدیمیِ `CLAUDE_CODE_OAUTH_TOKEN`/`OVERSIGHT_EXTERNAL_TOKEN`/`OVERSIGHT_BACKEND_URL` ِ آن workflow را اگر خواستید پاک کنید (من به secret ها دسترسی ندارم).
- **[TODO]** موارد «باز» در OVERSIGHT.md به‌روزرسانیِ (و).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · ۵ بازبینِ مستقل + pytest + next build + Playwright محلی + لاگ‌های Render

## 2026-11-15 (۲۴) — «موارد باز» ِ بازبینیِ کارتِ پروژه، بسته شد

- **[OWNER]** «موارد باز مانده رو هم انجام بده».
- **[CHANGE]** `routes/oversight.py`: `_BULK_VERIFY_STATE` (سراسری) ⇐ `_new_bulk_state()` + `_BULK_STATES[watched_id]` + `_bulk_running_other`؛ شروع با `_spawn_bg` (مرجع نگه داشته می‌شود).
  `oversight_service`: `report_counts_by_watched` در `/status`؛ `_scheduled_run` + `_RUNNING_RUNS` (اجرای خودکار در پس‌زمینه)؛ فیلترِ همگام‌سازیِ اول. `external_prompts.require_external_token`:
  محدودهٔ کلیدِ runner (۴۰۳ برای پروژهٔ دیگر). `oversight_verifier._enough_real_passes`: نرمال‌سازی به شمارهٔ AC و حداقلِ ۲ بی AC ِ ذخیره‌شده (تستِ قبلی آگاهانه تغییر کرد).
  فرانت: شمارهٔ گزارش‌ها از سرور؛ ادغامِ polling تسکِ تازه‌بایگانی‌شده را نگه می‌دارد.
- **[VERIFY]** `tests/test_oversight_open_items_2026_11_15.py` (۵ تست) + به‌روزرسانیِ دو تستِ قبلی؛ pytest ۸۰۸ سبز؛ next build سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest + next build

## 2026-11-15 (۲۵) — فوری PM-INS-0002: «بازرس ویژه» با تنها مدلِ روشن (cloud_code) و چیدمانِ ۱۳۶۰px

- **[OWNER]** برگهٔ فوریِ PM-INS-0002 (بند ۱۲): (۱) «دستیار بازرس هوشمند» می‌گوید «مدلی انتخاب نشده» در حالی که تنها مدلِ روشن cloud_code است — باید خودکار
  بهترین مدلِ روشن (رتبهٔ موفقیت) انتخاب و پیامِ روشن داده شود؛ (۲) در ۱۳۶۰px پنلِ چت زیرِ منوی کناری بریده می‌شود؛ (۳) پیش‌نمایشِ «دکمه پاور» را مالک بعداً گزارش می‌کند.
- **[FINDING]** `/inspector/models` و `_smart_select_model` «در دسترس بودن» را فقط با `provider in ai_manager._services` می‌سنجیدند؛ cloud_code سرویسِ کلیددار ندارد
  (dispatcher ِ OAuth است) ⇒ همیشه `enabled=false` و انتخابِ خودکار به `gemini-2.0-flash` ِ خاموش برمی‌گشت. مدل‌ها هم فقط با دکمهٔ پاور بار می‌شدند.
- **[FINDING]** ردیفِ اسکرین/چت عرضِ ثابتِ ۸۴۰+۳۸۰px داشت (+ منوی کناری ⇒ سرریز در ۱۳۶۰px).
- **[CHANGE]** `render_logs._oauth_model_ready` (dispatcher + توکن، همان قاعدهٔ `ai_manager.get_available_models`) در `/inspector/models` و `_smart_select_model`.
  فرانت `projects/[id]`: بارگذاریِ مدل‌ها هنگامِ باز شدنِ صفحه؛ سرِ چت «✨ خودکار: <نامِ مدل>» / «⚠️ هیچ مدلِ روشنی نیست — …»؛ ردیف `flex-wrap` با `flex: 1 1 560px / 340px`.
- **[VERIFY]** `tests/test_inspector_oauth_model_ready.py` (۳ تست)؛ pytest ۸۱۱ سبز؛ next build سبز. محلی با توکنِ ساختگی: `/inspector/models` فقط `cloud_code` را روشن و
  `smart-select-model` آن را برگزید؛ Playwright در ۱۳۶۰ و ۱۶۰۰px: سرِ چت «✨ خودکار: Cloud Code (Claude OAuth)»، بی‌سرریزِ افقی (scrollWidth = clientWidth).
- **[TODO]** بند ۳ (پیش‌نمایش/پاور) منتظرِ گزارشِ مالک.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest ۸۱۱ + next build + Playwright محلی ۱۳۶۰/۱۶۰۰px

## 2026-11-15 (۲۶) — فوری PM-INS-0005: نمرهٔ «۰» ِ تستِ توانایی، «API ✓» ِ بی‌پشتوانه، خاموش‌شدنِ خودبه‌خود

- **[OWNER]** برگهٔ فوریِ PM-INS-0005: همهٔ ۲۲ مدل خاموش دیده شدند؛ پس از روشن‌کردنِ ۷ مدل، gpt-4o-mini، claude-sonnet-4-6، claude-haiku-4-5 و sonar در «تست توانایی» «۰ مبتدی»
  گرفتند با اینکه کارت «API ✓» بود. خواسته: (۱) علتِ واقعیِ هر ۰ در کارت؛ (۲) «API ✓» فقط پس از فراخوانیِ واقعیِ موفق؛ (۳) مدل‌های روشن خودبه‌خود خاموش نشوند؛
  (۴) بازرس/اتاق فرمان/دستیار پیش‌فرض را از مدل‌های موفق بگیرند.
- **[FINDING]** خطای هر تست در `categories[*].tests[*].error` بود ولی UI فقط نمرهٔ کلی (۰) و نشانِ «مبتدی» را نشان می‌داد. «API ✓» فقط «کلیدِ provider هست» بود.
- **[FINDING]** پاک‌سازیِ فعال‌سازیِ موقت (`render_logs` سه جا) مدلی را که `temporary_enabled=1` دارد خاموش می‌کند — و روشن‌کردنِ دستیِ مالک آن پرچم را پاک نمی‌کرد ⇒ مدلِ
  روشن‌شده توسطِ مالک بعداً خاموش می‌شد. toggle ِ مدلی که ردیفِ DB نداشت همیشه `enabled=0` می‌ساخت ⇒ «روشن کن» برای مدلی با پیش‌فرضِ خاموش، خاموش می‌ماند.
- **[CHANGE]** `model_capability_tester`: `errors`، `calls_ok/calls_total`، `all_failed` + `record_last_call` (در `ModelSettings.advanced_settings["last_call"]`، بی‌مهاجرت).
  `routes/models.py`: `last_call` در `/api/models`؛ پاک‌کردنِ `temporary_enabled` در PUT/toggle/batch-update؛ toggle ِ بی‌ردیف = برعکسِ پیش‌فرضِ رجیستری.
  فرانت `ModelsView`: نشانِ سه‌حالته (API ✓ / کلید ✓ · آزموده نشده / API ✕ فراخوانی شکست خورد) و جعبهٔ خطای واقعی؛ پس از تست فهرست تازه می‌شود. `services/api.ts`: `last_call`.
- **[VERIFY]** `tests/test_model_last_call_pm_ins_0005.py` (۴ تست)؛ pytest ۸۱۵ سبز؛ next build سبز؛ Playwright محلی `/settings?view=models` در ۱۳۶۰px: gpt-4o-mini با خطای ثبت‌شدهٔ ۴۰۱
  جعبهٔ قرمز و «API ✕» نشان داد، deepseek-chat «API ✓»، بقیه «کلید ✓ · آزموده نشده».
- **[TODO]** بند ۴: بازرس ویژه از رتبهٔ موفقیت می‌گیرد (`_smart_select_model`، و از PM-INS-0002 با cloud_code)؛ اتاق فرمان و دستیار هنوز سنجیده/هم‌سو نشده‌اند. علتِ
  «همهٔ ۲۲ خاموش» در production و ناهمخوانیِ ✅ های فهرستِ «مدل پیش‌فرض استخراج» هم هنوز بررسی نشده — دورِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest ۸۱۵ + next build + Playwright محلی

## 2026-11-15 (۲۷) — فوری PM-INS-0006: چتِ «بازرس ویژه» با یک مدلِ خراب از کار نمی‌افتد

- **[OWNER]** برگهٔ فوریِ PM-INS-0006 (تستِ ناظر ۲۲:۲۴ و ۲۲:۲۶ دبی): (۱) پیش از روشن‌کردنِ پاورِ پیش‌نمایش «ساختارمندسازی ناموفق: Failed to fetch» و «❌ ارتباط با
  سرور قطع شد»؛ (۲) با رادیوی «Local AI»، انتخابِ خودکار cloud_code را برداشت و 400 «Claude Code 1.0.110 does not support this model» گرفت؛ (۳) هیچ fallback
  به gemini-2.5-flash / deepseek-chat نبود («کار با ضعیف‌ترین مدل‌ها»)؛ (۴) سرِ چت «مدلی انتخاب نشده» و «⚠️ GitHub متصل نیست» با اینکه پروژه از GitHub سینک است؛
  (۵) «خطا در دسترسی GitHub» در واقع خطای مدل بود. پذیرش: «آخرین commit چیست؟» با پاورِ خاموش/روشن و هر دو موتور جوابِ درست، مدلِ بعدی وقتی یکی خطا داد، و نامِ
  مدلِ پاسخ‌دهنده.
- **[FINDING]** (۱) ۲۲:۲۴ دبی = ۱۸:۲۴Z، یک دقیقه پس از کامیتِ `2b3626d` (۱۸:۲۳:۳۰Z) — سرور وسطِ دیپلوی بود؛ چت به پاور وابسته نیست، ولی تلاشِ خودکار کورکورانه ۳ ثانیه
  بعد می‌زد و پیام می‌گفت «ارتباط قطع شد». (۲) `cloud_code_service` خود را `claude-cli/1.0.110` معرفی می‌کرد؛ تستِ توانایی با tier=opus می‌گذشت ولی مسیرِ بازرس
  (`min_tier=sonnet`/auto) مدلِ تازه‌تری می‌گرفت که این نسخه را نمی‌پذیرد. `_smart_select_model` در مسیرِ Local AI بین مدل‌های API و OAuth فرقی نمی‌گذاشت.
  (۳) هر خطای مدل در smart-chat پایانِ کار بود. (۴) بازرس فقط کلیدِ `api_key_github` را می‌خواند، سینکِ پروژه `github_token`/`GITHUB_TOKEN` را هم.
  (۵) فراخوانیِ مدل برای «انتخابِ فایل» داخلِ try ِ GitHub بود ⇒ هر خطای مدل «خطا در دسترسی GitHub» نام می‌گرفت. پرامپتِ سؤال هیچ تاریخچهٔ کامیتی نداشت.
- **[CHANGE]** `cloud_code_service`: نسخهٔ CLI از env `CLOUD_CODE_CLI_VERSION` (پیش‌فرض 2.1.0)؛ 400 ِ «does not support this model» ⇒ اگر نسخهٔ لازم را نام برد یک‌بار
  ارتقا و تکرار، وگرنه مدلِ بعدیِ فهرست (حداکثر ۳)، و مدلِ ردشده از picker کنار می‌رود؛ راهنمای فارسی. `render_logs`: `_FallbackAIManager` (پراکسیِ هر درخواستِ
  smart-chat — مدلِ خراب ⇒ gemini-2.5-flash، deepseek-chat، …، OAuth آخر؛ مدلِ کارا چسبنده؛ یادداشتِ «⚠️ مدل X خطا داد — با Y ادامه» در SSE؛ همه خراب ⇒
  `InspectorModelError`)؛ `_smart_select_model` اول فقط مدل‌های API، cloud_code فقط وقتی هیچ مدلِ API نیست (خواستهٔ PM-INS-0002 حفظ شد)؛ `_github_token_from_db`
  (هر سه کلید، ۱۷ جا)؛ برچسبِ «خطای مدل (نه GitHub)»؛ ۵ کامیتِ آخر (زنده از GitHub) در پرامپتِ سؤال. فرانت `projects/[id]`: «Failed to fetch» ⇒ پیامِ روشن
  «سرور پاسخ نداد (دیپلوی/بیدارشدن — ربطی به پاور ندارد)» و انتظار برای `/health` تا ۹۰ ثانیه پیش از ارسال/تلاشِ دوباره؛ موتورِ Cloud Code بی‌پاسخ ⇒ همان پیام
  خودکار با Local AI (`_forceLocal`) و نامِ مدلِ پاسخ‌دهنده زیرِ پاسخ.
- **[VERIFY]** `tests/test_inspector_model_fallback.py` (۵ تست: تشخیص و ارتقای نسخه، fallback و چسبندگی، خطای مدل)؛ pytest ۸۲۰ سبز؛ next build سبز. اجرای زنده با
  توکنِ واقعیِ Cloud Code در این محیط ممکن نبود — پس از دیپلوی باید سنجیده شود.
- **[TODO]** اگر پیامِ 400 نسخهٔ لازم را نام نبرد و 2.1.0 هم کم باشد، `CLOUD_CODE_CLI_VERSION` را روی Render بگذارید (تا آن موقع fallback جواب می‌دهد).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest ۸۲۰ + next build

## 2026-11-15 (۲۸) — فوری PM-INS-0008: «اجرای خودکار از خرداد اجرا نشده» در اتاق فرمان

- **[OWNER]** برگهٔ فوریِ PM-INS-0008 (بند ۸ اتاق فرمان): کارتِ هر ۹ پروژه «▶️ اجرای خودکارِ تسک‌ها هر 96 ساعت · آخرین: ۱۴۰۵/۳/۹ · بعدی: ۱۴۰۵/۳/۱۷» نشان
  می‌دهد با اینکه خودمختاری auto است و ۱۳۰۵ تسک باز است. خواسته: علت (زمان‌بند/worker/قفل) پیدا و رفع شود؛ «بعدی» ِ گذشته قرمز «عقب‌افتاده» با دکمهٔ «اجرای الان»؛
  «هیچ مدلی انتخاب نشده» در مدل‌های نظارت ⇒ پیش‌فرضِ خودکار (cloud_code یا deepseek-chat). پذیرش: «آخرین» تاریخِ امروز و نتیجه در گزارش‌ها.
- **[FINDING]** دادهٔ زندهٔ `/api/oversight/watched` (با توکنِ ناظر، فقط خواندن): هر ۹ پروژه `verify_only_mode=true`، `default_execution_mode=manual`، `next_run_at` همه
  ۲۰۲۶-۰۶-۰۷ ۰۷:۰۵. زمان‌بند (حلقهٔ ۶۰ ثانیه‌ای، لاگِ «Oversight scheduler loop started» در Render) سالم است؛ در بندِ ۳ ِ `_scheduler_tick_inner` پروژهٔ «فقط verify»
  عمداً `continue` می‌شود — پس اجرا نمی‌شود و `next_run_at` هم جلو نمی‌رود، ولی کارت همان خطِ «▶️ … بعدی» ِ کهنه را می‌نوشت. شبیه‌سازیِ محلیِ tick با پروژهٔ
  بدونِ verify-only، `next_run_at` را درست جلو برد. ۸ پروژه `selected_models=[]` داشتند.
- **[DECISION]** «فقط verify» تنظیمِ مالک است و خاموش‌کردنش یعنی اجرای خودکارِ تسک‌ها روی ۹ مخزن — **روی production عوض نشد**؛ تصمیمش با مالک (needs-owner).
- **[CHANGE]** `oversight_service`: `autorun_state` (schedule_off / not_auto / verify_only / overdue / running / ok + شمارِ تسک‌های آمادهٔ auto از pending)،
  `autorun_now` (یک دورِ اجرا در پس‌زمینه، «فقط verify» را رعایت می‌کند و دلیل را برمی‌گرداند؛ بدونِ تسکِ auto «آخرین» را جعل نمی‌کند)، `_default_watch_models`
  (default_models ِ مالک، وگرنه deepseek-chat، وگرنه cloud_code) در `list_watched.effective_models` و اسکنِ زمان‌بندی‌شدهٔ بی‌مدل. route ِ
  `POST /api/oversight/watched/{id}/autorun-now`. فرانت `oversight`: خطِ اجرای خودکار وضعیتِ واقعی را می‌گوید (کهربایی برای «فقط verify»، قرمز «⚠️ عقب‌افتاده»)،
  دکمهٔ «▶️ اجرای الان» با پیامِ سرور؛ «✨ پیش‌فرضِ خودکار: …» به‌جای «هیچ مدلی انتخاب نشده»؛ انتخابِ مدل‌های نظارت بی‌انتخاب ⇒ deepseek-chat/cloud_code (فقط محلی).
- **[VERIFY]** `tests/test_oversight_autorun_state_pm_ins_0008.py` (۳ تست)؛ pytest ۸۲۳ سبز؛ next build سبز. رندرِ زنده نشده.
- **[TODO]** مالک: برای اجرای خودکار، «فقط verify» را در کارتِ پروژه خاموش و حالتِ اجرای تسک‌ها را auto_via_* کند؛ بعد «اجرای الان».

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest ۸۲۳ + next build + خواندنِ دادهٔ زنده

## 2026-11-15 (۲۹) — فوری PM-INS-0012: «عامل» و «ضبط» ِ بازرس ویژه

- **[OWNER]** برگهٔ فوریِ PM-INS-0012 (وارسی ۰۱:۱۷ دبی، پاور روشن، نوارِ بالای اسکرین): (۱) «🖱 عامل» با Gemini 2.5 Flash و تیکِ «اول با Auth Recipe وارد شو»
  در گام ۲ ناموفق: «The website requires login, but the Google login is not configured» — عامل حتی واردِ خودِ AI Creator نمی‌شود؛ Recipe پیکربندی شود یا از نشستِ
  واردشدهٔ همین مرورگر استفاده کند، و اگر Recipe نیست پیش از شروع صریح بگوید. پذیرش: «از منو به آرشیو برو و تعداد گفت‌وگوها را بگو» با Gemini Flash و DeepSeek.
  (۲) «🎬 ضبط» با کلیکِ واقعی هیچ پنجره/نشانگری نشان نداد. (۳) بازشدنِ پنجرهٔ عامل در چت «🔴 لایه خطا شناسایی شد» ثبت کرد — false positive.
- **[FINDING]** (۱) `login_state_for` فقط Recipe ِ پروژهٔ هم‌میزبان را می‌شناسد؛ AI Creator ورودِ گوگل دارد و توکنِ جلسه را در `localStorage['pm.auth.token']` نگه می‌دارد؛
  مرورگرِ عامل جلسه نداشت، و چون `allowed_hosts` میزبانِ API را نداشت، فراخوانی‌های داده هم بسته می‌شد. بی‌Recipe چیزی گفته نمی‌شد.
  (۲) `openPicker` پیش از بازکردنِ پنجره منتظرِ مجوزِ میکروفون می‌ماند؛ و پنجره‌ها `fixed` داخلِ نوارِ اسکرین بودند (والدِ بریده/transform‌دار ⇒ نامرئی).
  (۳) تشخیص‌دهندهٔ «لایه خطا» هر لایهٔ fixed/absolute ِ بزرگ یا z>1000 (هر مودال) را خطا می‌شمرد.
- **[CHANGE]** `routes/browser_agent`: `use_session` — وقتی صفحهٔ شروع همان سایتِ درخواست‌دهنده است (هدرِ Origin) و Recipe نیست، توکنِ **خودِ** کاربر در
  `localStorage` ِ زمینهٔ یک‌بارمصرفِ مرورگرِ عامل گذاشته می‌شود (`_own_session_state`؛ هرگز برای سایتِ دیگر)؛ بی‌Recipe و بی‌جلسه ⇒ «⚠️ Auth Recipe نیست» پیش از شروع.
  `BrowserAgentPanel`: روی همین برنامه `use_session` و افزودنِ میزبانِ API به میزبان‌های مجاز. `InspectorRecordingPanel`: پنجره اول باز می‌شود (بررسیِ میکروفون
  بعد، با سقفِ ۱۵ ثانیه) و همهٔ پنجره‌ها/نوارِ «⏺ زمان + ⏹ پایان» با portal در `<body>`. پل‌های بازرس (`InspectorBridge.tsx` و سه نسخهٔ JS در `render_logs`):
  «لایه خطا» فقط وقتی لایه شبیهِ خطاست (overlay ِ خطای Next/Vite/webpack یا واژه‌های خطا).
- **[VERIFY]** `tests/test_browser_agent_own_session_pm_ins_0012.py` (۲ تست)؛ pytest ۸۲۵ سبز؛ next build سبز. اجرای واقعیِ عامل/ضبط در این محیط سنجیده نشد.
- **[TODO]** پذیرشِ زنده (آرشیو: ۱ گفت‌وگو، ۳ مناظره) با Gemini Flash و DeepSeek پس از دیپلوی؛ پروژه‌های دیگر هنوز Recipe ِ خودشان را لازم دارند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-15 · pytest ۸۲۵ + next build

## 2026-11-16 (۳۰) — فوری PM-INS-0007: آرشیو (بند ۴) + بازرس ویژه (بند ۱۲a)

- **[OWNER]** برگهٔ فوریِ PM-INS-0007 (وارسی ۲۳:۰۵ دبی): آرشیو سیم‌کشیِ درستی دارد، ولی (۱) مناظرهٔ «نظرتون راجع به این اکسپرت چیه» دوبار با همان زمان
  ۱۴۰۴/۱۰/۱۴ ۱۵:۴۰:۴۰ آمده؛ (۲) «در چه زمینه هایی بهتر میتونید…» از ۱۴۰۴/۱۱/۱۲ هنوز «synthesizing» است؛ (۳) برچسب‌های وضعیت فارسی شوند. بازرس ویژه:
  (۴) «آخرین commit چیست؟» «درخواست اقدام» شد و با deepseek-chat در حالتِ عامل رفت (۵۱هزار توکن) در حالی که سرِ چت «Cloud Code» می‌گفت — نامِ مدلِ واقعی؛
  (۵) عامل گفت ابزارِ خواندنِ commit ندارد — `list_commits` بدهید. پذیرش: با یک سؤالِ ساده پاسخ با هشِ commit و نامِ مدلِ واقعی.
- **[FINDING]** (۱) `DebateService.list_sessions` هر فایل را جدا برمی‌گرداند؛ ساختِ دوباره (دوبار ارسال) دو شناسه با همان متن/ثانیه ساخته بود.
  (۲) کارِ پس‌زمینهٔ مناظره با ری‌استارتِ سرور می‌میرد و وضعیتِ میانی هرگز عوض نمی‌شد. (۳) `archive/page.tsx` مقدارِ خامِ enum را نشان می‌داد.
  (۴) طبقه‌بندِ LLM دستور دارد «در شک ⇒ ACTION»؛ مسیریابیِ فاز ۲ مدلِ نقشِ orchestrator (این‌جا deepseek-chat) را برمی‌دارد و پیامش «Claude» ِ ثابت بود؛
  سرِ چت در حالتِ خودکار فقط حدس می‌زد (اولین مدلِ روشن). (۵) `_build_tools` هیچ ابزارِ کامیتی نداشت (فقط مسیرِ QUESTION ۵ کامیت را در پرامپت می‌گذاشت).
- **[CHANGE]** `debate_service`: `list_sessions` بی‌تکرار بر پایهٔ (متن، ثانیهٔ ساخت) — آن‌که جلوتر رفته می‌ماند؛ **هیچ فایلی حذف نمی‌شود** و با شناسه در دسترس است.
  `_reconcile_stale`: وضعیتِ میانی (pending/running/scoring/judging/synthesizing/generating/summarizing) که >۲ ساعت دست نخورده ⇒ با نتیجه `completed`، بی‌نتیجه
  `failed`، با `metadata.stale_reconciled` و ذخیره روی دیسک. `archive/page.tsx`: `DEBATE_STATUS_FA` برای کارت، فیلتر و جزئیات.
  بازرس: `services/inspector_quick_classify.py` (پرسشِ کوتاهِ بی‌مشکل ⇒ QUESTION بی‌فراخوانیِ مدل؛ ریپلای همچنان با LLM)؛ ابزارِ `list_commits` در `inspector_agent`
  (+ `format_commits`) و در `cloud_code_executor`، و معرفی در پرامپتِ عامل؛ پیامِ «🧠 برای این کار از {مدل} (حالت عامل)» با نامِ واقعی؛ سرِ چت پس از پاسخ
  «✨ خودکار — پاسخِ آخر: <مدلِ واقعی>» (و در Cloud Code «موتور: Cloud Code · پاسخِ آخر: …»).
- **[VERIFY]** `tests/test_pm_ins_0007_archive_and_inspector.py` (۶ تست: طبقه‌بندِ سریع، ابزار در هر دو موتور، قالبِ کامیت، تکرار، گیرکرده/زنده)؛ pytest ۸۳۱ سبز؛
  next build سبز. دادهٔ واقعیِ آرشیو و پاسخِ زندهٔ بازرس در این محیط سنجیده نشد (دسترسی به سرورِ production نیست).
- **[TODO]** مالک پس از دیپلوی: در بازرس «آخرین commit چیست؟» بپرسد (باید «سؤال» باشد، با هش و نامِ مدل)؛ آرشیو را تازه کند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest ۸۳۱ + next build

## 2026-11-16 (۳۱) — فوری PM-INS-0004: نمودارها — تکرار در فهرست + نمودار ذیلِ هر پروژه

- **[OWNER]** برگهٔ فوریِ PM-INS-0004 (بند ۳ و «نمودار ذیل هر پروژه»): (۱) در `/projects?view=diagrams` فهرستِ «پروژه» «Detective-1 · fullstack» را دوبار
  (اول و آخر) نشان می‌دهد — تکراری حذف شود؛ (۲) نمودارها ذیلِ هر پروژه هم دیده شوند — در صفحهٔ هر پروژه نمودارهای ذخیره‌شدهٔ همان پروژه و «رسم خودکار»،
  بدونِ حذفِ تبِ فعلی.
- **[FINDING]** دادهٔ زنده (`/api/diagrams/projects`): `local proj_fa454439 Detective-1 fullstack` و `github … mahdighandi1989/Detective-1 fullstack` —
  پروژهٔ محلی با `github_owner/github_repo` به همان مخزنِ تحت نظارت وصل است. نمودارها هیچ ذخیره‌گاهِ سمتِ سرور نداشتند (فقط `localStorage`).
- **[CHANGE]** `routes/diagrams.py`: `_local_repo_full_name` و ردکردنِ مخزنِ تحت نظارتی که پروژهٔ محلیِ وصل دارد (فیلدِ `repo` روی موردِ محلی)؛
  `GET/POST /api/diagrams/saved` (کلید `local:<id>`/`github:<id>`، فایلِ `DATABASE_DIR/diagrams_saved.json`، تکراری ذخیره نمی‌شود، سقفِ ۲۰۰ با ۴۰۹ — بی‌حذف).
  فرانت: `components/ProjectDiagramsPanel.tsx` (فهرستِ تاشوی نمودارهای ذخیره‌شده با رندرِ Mermaid، انتخابِ نوع، «🪄 رسم خودکار» ⇐ ذخیره)، تبِ تازهٔ
  «📈 نمودارها» در `/projects/[id]` (+ `?tab=diagrams`)؛ `DiagramsView` رسمِ خودکار را ذیلِ همان پروژه هم ذخیره می‌کند؛ `siteMap` به‌روز. هیچ تبی حذف نشد.
- **[VERIFY]** `tests/test_pm_ins_0004_project_diagrams.py` (۳ تست)؛ pytest ۸۳۴ سبز؛ next build سبز؛ پس از دیپلوی عکسِ فهرستِ پروژه و تبِ تازه از production.
- **[TODO]** —

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest ۸۳۴ + next build

## 2026-11-16 (۳۲) — PM-INS-0004 تکمیل: تبِ نمودارها روی صفحه‌های واقعیِ پروژه

- **[FINDING]** عکسِ production پس از d564727: `/projects/proj_fa454439` «پروژه پیدا نشد» — صفحهٔ `/projects/[id]` پروژه‌های `gh_…` (ورودِ GitHub) و `proj_…` ِ
  `project_service` را باز می‌کند، نه پروژه‌های `simple_creator` که فهرستِ نمودارها می‌شناسد. پس تبِ تازه با `source=local` برای این صفحه‌ها کلیدِ غلط داشت.
- **[CHANGE]** `diagrams._project_key`: هر مخزن یک کلید (`github:owner/repo`، کوچک‌حرف) — شناسهٔ «تحت نظارت»، `owner/repo` و پروژهٔ محلیِ وصل به مخزن همه به آن می‌رسند؛
  `_get_project_payload("local")` اگر در `simple_creator` نبود از `project_service` می‌خواند. صفحهٔ پروژه: `gh_…` ⇒ `source=github` با `owner/repo` از
  `metadata.source_url`، بقیه ⇒ `source=local` با شناسهٔ خودش.
- **[VERIFY]** `tests/test_pm_ins_0004_project_diagrams.py` ۵ تست؛ pytest و next build سبز؛ پس از دیپلوی عکس از `/projects/gh_mahdighandi1989_detective_1?tab=diagrams`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build

## 2026-11-16 (۳۳) — فوری PM-INS-0009: نام‌گذاریِ کلیک/فوکوس در اسکرینِ بازرس

- **[OWNER]** برگهٔ فوریِ PM-INS-0009 (وارسی ۲۳:۳۶ دبی): پاور، Reload، تشخیصِ scan، سشن‌های آرشیو و ثبتِ کلیک ✓. ایرادها: (۱) کلیک روی منوی همبرگری داخلِ اسکرین
  «کلیک کردی روی  (pointerdown)» با متنِ خالی — دکمه‌های آیکونی از aria-label/title/selector نام بگیرند؛ (۲) بازشدنِ منوی کشویی «🔴 لایه خطا» شد (false positive)؛
  (۳) فوکوس‌ها «عنصر ناشناخته».
- **[FINDING]** (۱) `InspectorBridge.tsx`: `if (!(el instanceof HTMLElement)) return ""` — هدفِ کلیک روی آیکون یک `<svg>`/`<path>` است (Element، نه HTMLElement) ⇒ رشتهٔ خالی؛
  سه نسخهٔ JS در `render_logs` هم بی‌متن فقط تگ/کلاس می‌دادند. (۳) رویدادِ focus روی خودِ window (نه عنصر) ⇒ "" ⇒ «عنصر ناشناخته» در چت.
  (۲) پیش‌تر در 4c59a18 (۲۱:۳۷Z، دو ساعت پس از این برگه) رفع شده بود: «لایه خطا» فقط برای overlay ِ خطای واقعی یا متنِ خطا.
- **[CHANGE]** هر چهار پل: صعود با `closest(button,a,[role=button|menuitem|tab|switch],input,select,textarea,summary,label)` و نامِ دسترس‌پذیر
  (aria-label، title، alt، placeholder، name، aria-labelledby، `<title>`/alt/aria-label ِ درونی، data-testid) ⇒ «دکمه «باز کردن منو»»؛ فوکوس فقط برای Element.
  `Layout.tsx`: دکمه‌های باز/بستنِ منو `aria-label` و `title` گرفتند.
- **[VERIFY]** `tests/test_pm_ins_0009_bridge_names.py` (۳ تست)؛ `node --check` روی دو نسخهٔ JS و transpile ِ دو نسخهٔ TSX بی‌خطا؛ اجرای واقعیِ `getElementInfo` در Chromium:
  `path`/`svg`/`button` ⇒ «دکمه «باز کردن منو»»، title ⇒ «دکمه «بستن»»، window ⇒ "". pytest و next build سبز.
- **[TODO]** پلِ تزریق‌شده در مخزن‌های دیگر با «به‌روزرسانیِ پل» تازه می‌شود (خودکار نیست).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Chromium

## 2026-11-16 (۳۴) — فوری PM-INS-0013: «هاب همهٔ پروژه‌ها» — نظارتِ هر پروژه، فیدِ رویداد، آزمایشی/قدیمی

- **[OWNER]** برگهٔ فوریِ PM-INS-0013 (وارسی ۰۱:۵۲ دبی): هر ۹ مخزن در /projects و اتاق فرمان ✓، «مرکز نظارت» نمانده ✓. کمبودها: (۱) برای هر پروژه تبِ «نظارت و
  سرکشیِ همان پروژه» با برگه‌های باز/فوری/پاسخ‌داده و زمانِ دورِ بعدیِ ناظرِ همان پروژه، زنده (اول فقط‌خواندنی)؛ (۲) هر ایجاد/تغییر/حذفِ فایل یا کامیت در هر ۹
  ریپو در یک «فیدِ رویدادِ همهٔ پروژه‌ها» (خانه یا اتاق فرمان)؛ (۳) پروژه‌های محلیِ «تست» (active 0%) و تکمیل‌شده‌های قدیمی برچسب «آزمایشی/قدیمی» یا آرشیو — حذف نه.
- **[FINDING]** برگه‌های هر پروژهٔ دیگر (Detective-1، ALLIN1، قرآن) در پایگاه‌دادهٔ سرورِ خودِ آن پروژه است، نه در git؛ از git فقط دستورهای نسخه‌دار، شاخه‌های
  `supervisor-pending/*` و کامیت‌های برگه‌ها خواندنی است. نشانی و توکنِ خواندنِ سرورهای دیگر در این برنامه نیست.
- **[DECISION]** تب دو لایه دارد: «برگه‌های زنده» (این برنامه از DB؛ پروژهٔ دیگر از سرورش فقط با `PROJECT_SUPERVISION_SOURCES` در Render، توکن در متغیرِ محیطی)
  و «ناظر در خودِ مخزن» (همیشه از GitHub). بی‌تنظیم، تب صریح می‌گوید چرا برگه‌ها خوانده نشد — چیزی ساختگی نشان نمی‌دهد. «آزمایشی/قدیمی» فقط نمایشی و برگشت‌پذیر.
- **[CHANGE]** `services/project_supervision.py` + `api/routes/project_supervision.py` (`GET /api/project-supervision/repos|board|feed`، پشتِ دیوارِ ورود، فقط خواندن،
  کشِ ۵ دقیقه‌ای GitHub)؛ `components/ProjectSupervisionPanel.tsx` و تبِ «🛡️ نظارت و سرکشی» در `/projects/[id]` (`?tab=supervision`)؛
  `components/ProjectsEventFeed.tsx` بالای `/oversight` (`#events-feed`)؛ `views/ProjectsView.tsx` برچسب «🗄️ آزمایشی/قدیمی» + دکمهٔ «نمایشِ آزمایشی/قدیمی (n)».
- **[VERIFY]** `tests/test_pm_ins_0013_project_supervision.py` (۶ تست)؛ pytest ۸۴۵ سبز، next build سبز، `check_frontend_api` ۰ نامنطبق. اجرای محلی: `board` برای همین
  مخزن از DB + نسخهٔ ۳ ِ دو دستور از GitHub؛ `feed` کامیت‌های واقعی با فایل‌ها؛ عکس از `#events-feed` و `/projects` («تست» پنهان، دکمهٔ (1)).
- **[TODO]** مالک: برای دیدنِ برگه‌های زندهٔ Detective-1/ALLIN1/قرآن، `PROJECT_SUPERVISION_SOURCES` و توکنِ خواندنِ هر کدام را در Render بگذارد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Chromium

## 2026-11-16 (۳۵) — فوری PM-INS-0003: اتاق فرمان — وضعیتِ منفیِ گذرا، عددِ تبِ تسک‌ها، مدلِ پیش‌فرض

- **[OWNER]** برگهٔ فوریِ PM-INS-0003 (بندِ ۸ ِ طرح): (۱) هنگامِ باز شدن چند ثانیه «GitHub: توکن ندارد · Render: توکن ندارد · ۰ پروژه · ⚠️ توکن گیت‌هاب تنظیم نشده» —
  باید «در حال بارگذاری» باشد؛ (۲) تبِ «📋 تسک‌ها (0)» در حالی که کارت «۱۳۰۵ تسک فعال از ۱۹۲۰» می‌گوید؛ (۳) «هیچ مدلی انتخاب نشده» با ۱ مدلِ روشن — پیش‌فرضِ خودکار.
- **[FINDING]** (۱) `StatusCard` با `status === null` همان شاخهٔ «ناموفق» را می‌کشید و بنر شرطِ `!status?.github_token` داشت. (۲) عددِ تب `tasks.length` ِ فهرستِ
  کاملِ `/tasks?archived=all` بود (فعال+آرشیو) و وقتی آن درخواستِ سنگین نمی‌رسید ۰ می‌ماند — «نرسید» و «صفر است» یکی بودند. (۳) پیش‌فرضِ PM-INS-0008 فقط
  deepseek-chat یا cloud_code بود؛ مدلِ روشنِ دیگر، یا انتخابِ ذخیره‌شده‌ای که مدلش خاموش شده، به «هیچ مدلی» می‌رسید.
- **[CHANGE]** `frontend/src/app/oversight/page.tsx`: `StatusCard` حالتِ `loading`/`loadingText`؛ بنر فقط با وضعیتِ رسیده؛ `statusFailed` ⇒ «خوانده نشد — 🔄 بروزرسانی».
  `tasksLoad` (loading/ok/failed) و برچسبِ «تسک‌ها (N فعال از کل)» / «(در حال بارگذاری…)» / «(X فعال — فهرست بار نشد)» از عددِ سرور. انتخابِ مدل: اشتراکِ ذخیره با
  مدل‌های روشن؛ خالی ⇒ deepseek-chat ⇐ cloud_code ⇐ اولین مدلِ روشن.
- **[VERIFY]** next build سبز، pytest ۸۴۵ سبز. Chromium محلی با نگه‌داشتنِ پاسخِ `/status`: هر پنج کارت «در حال بارگذاری…»، بنری نیست، تب «تسک‌ها (در حال بارگذاری…)»؛
  پس از رسیدن: «تسک‌ها (0 فعال از 0)» (پایگاه‌دادهٔ محلیِ خالی). پیش‌فرضِ مدل محلی سنجیده نشد (محلی هیچ مدلِ روشنی نیست) — منطقش در کد خوانا است.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Chromium

## 2026-11-16 (۳۶) — فوری PM-INS-0010: نشانِ سه‌حالتهٔ کلیدها در خانه، آمارِ زندهٔ راهنما، جزوهٔ همهٔ پروژه‌ها

- **[OWNER]** برگهٔ فوریِ PM-INS-0010 (بندهای ۹، ۱۰، ۱۱ ِ طرح — وارسی ۰۰:۱۰ دبی): خانه، راهنما و جزوه کار می‌کنند ✓. ریزه‌کاری‌ها: (۱) کارتِ «مدل‌های روشن ۴» می‌نویسد
  «کلیدِ openai، claude، gemini، deepseek، perplexity» در حالی که تستِ توانایی کلیدِ openai و claude را نامعتبر نشان داد — همان نشانِ سه‌حالتهٔ صفحهٔ مدل‌ها؛
  (۲) کادرِ «آمار» ِ دایرهٔ راهنما (تبِ نمای کلی) سه عددِ بی‌برچسب (۱۰، ۴، ۰) دارد که با خانه (۹ مخزن، ۴ مدل، ۱۳۰۵ تسک) نمی‌خواند — از همان دادهٔ زنده؛
  (۳) جزوه فقط مالِ project-management است — انتخابِ پروژه تا جزوه/دفتر کارِ هر مخزنِ تحتِ نظارت (مثلِ Detective-1/docs/HANDBOOK) هم خوانده شود.
- **[FINDING]** (۱) راهنمای کارت فقط `available` ِ `/api/settings/providers` (= کلید تنظیم شده) را فهرست می‌کرد؛ `last_call` ِ هر مدل (PM-INS-0005) را نمی‌دید.
  (۲) آن سه عدد شمارِ خودِ متنِ راهنما بودند (المان/قابلیت/نکته)، نه آمارِ برنامه. (۳) `repo_docs` فقط `SELF_REPO` را می‌خواند و برای فایلِ نیافته به نسخهٔ محلی برمی‌گشت.
- **[CHANGE]** `frontend/src/lib/liveStats.ts` (تازه): `useLiveStats` + `providerKeyStates` (آخرین فراخوانیِ واقعیِ هر provider ⇒ ok/failed/untested) — منبعِ واحدِ
  خانه و راهنما. `app/page.tsx`: چیپ‌های `openai ✕ · gemini ✓ · perplexity ?` زیرِ کارت (خطای واقعی در title)، کارت با کلیدِ شکست‌خورده قرمز.
  `components/help/HelpSystem.tsx`: «آمارِ زندهٔ برنامه» (مخزن/مدلِ روشن/تسکِ فعال/برگهٔ باز + کلیدها) و «آمارِ همین راهنما» با برچسبِ صریح.
  `services/repo_docs.py`: پارامترِ `repo_name` در `read_text|list_dir|commits_page` (شاخهٔ پیش‌فرضِ همان مخزن، کشِ جدا، بی‌بازگشت به محلی).
  `api/routes/handbook.py`: `GET /api/handbook/repos`؛ پارامترِ `repo` روی `docs|doc|search|export`، محدود به `project_supervision.watched_repos()` (غیرِ آن 404،
  نامِ بد 400)؛ کشفِ گسترده‌ترِ اسنادِ مخزنِ دیگر (ریشه، docs، docs/<پوشه>، experiences + CHANGELOG ِ همان مخزن؛ ACTIVITY فقط مالِ این برنامه).
  `app/handbook/page.tsx`: انتخابگرِ «📁 پروژه» (`?repo=`)، همهٔ پیوندها/جست‌وجو/خروجی با همان پروژه؛ مخزنی که HANDBOOK ندارد اولین سندش باز می‌شود.
- **[VERIFY]** `tests/test_pm_ins_0010_handbook_repos.py` (۴ تست: فهرستِ مخزن‌ها، کاتالوگ/سند/جست‌وجو/خروجیِ مخزنِ دیگر با GitHub ِ ساختگی، محدودیتِ فهرستِ پایش،
  بی‌بازگشت به محلی)؛ pytest ۸۴۹ سبز، next build سبز. Chromium محلی (پاسخِ مدل‌ها شبیه‌سازی‌شده): کارت «openai ✕ · claude ✕ · gemini ✓ · deepseek ✓ · perplexity ?»،
  راهنما «۱ مخزنِ تحتِ پایش · ۴ مدلِ روشن · …» برابر با خانه، انتخابگرِ پروژه با Detective-1. خواندنِ واقعیِ Detective-1 از GitHub در این محیط سنجیده نشد
  (GitHub از سندباکس 403 می‌دهد) — روی Render با توکنِ GitHub می‌خواند.
- **[TODO]** مالک: پس از دیپلوی `/handbook?repo=mahdighandi1989/Detective-1` را باز کنید؛ اگر مخزن خصوصی است، توکنِ GitHub ِ «اتاق فرمان» باید به آن دسترسی داشته باشد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Chromium

## 2026-11-16 (۳۷) — فوری PM-INS-0011: مدل‌ها و تنظیمات — لاگ رندر، نشانِ کلیدها، ایمیلِ بی‌SMTP، مصرفِ یکپارچه

- **[OWNER]** برگهٔ فوریِ PM-INS-0011 (X9، وارسی ۰۰:۴۵ دبی، فقط مشاهده): زیرتب‌ها باز می‌شوند ✓. ایرادها: (۱) «📋 لاگ رندر» پس از ۱۵ ثانیه هنوز «در حال بارگذاری...»
  بی‌لاگ و بی‌خطا؛ (۲) «🤖 کلیدهای AI» برای OpenAI و Claude «✓ فعال» با وجودِ «Incorrect API key / invalid x-api-key» در تستِ توانایی — نشانِ سه‌حالته؛
  (۳) «🔔 نوتیفیکیشن»: Email «فعال» ولی «⚠️ SMTP credentials کامل نیست» — خودکار خاموش یا هشدارِ قرمز؛ (۴) «📊 مصرف AI»: امروز = ۷ روز = ۳۰ روز = 85.5K / 42
  و «آخرین درخواست: ۴ ساعت پیش» در حالی که بازرس ویژه ساعت ۲۲:۵۸ حدود ۵۱هزار توکن مصرف کرد — همه را یکپارچه ثبت کنید.
- **[FINDING]** (۱) بارگذاریِ اولیه منتظرِ `services/refresh` + `logs/fetch` از **همهٔ** سرویس‌ها پشتِ‌سرِهم بود و نشستِ aiohttp ِ Render timeout نداشت (پیش‌فرض ۳۰۰ ثانیه)؛
  شکست‌ها فقط `console.error` بودند؛ و فرانت `data.saved` را می‌خواند در حالی که مسیر `total_saved` برمی‌گرداند. (۲) نشان فقط «کلید هست» بود. (۳) فقط خطِ کهربایی.
  (۴) همهٔ مسیرها (بازرس، دستیار، اتاق فرمان، تستِ توانایی) از `ai_manager.generate` می‌گذرند، ولی فراخوانیِ **شکست‌خورده** و مسیرِ OAuth (cloud_code) هرگز ثبت
  نمی‌شد و `create_task` ِ ثبت ارجاع نداشت (ممکن است پیش از اجرا جمع‌آوری شود). «۴ ساعت پیش» = اختلافِ دبی (+۴): `created_at` UTC ِ بی‌منطقه است و مرورگر محلی می‌خواند.
  برابریِ امروز/۷/۳۰ روز یعنی ردیفی قدیمی‌تر از امروز در `ai_logs` نیست — این را در production نتوانستم بسنجم.
- **[CHANGE]** `RenderLogsPanel.tsx`: لاگ‌های DB فوراً (سقفِ ۱۵ ثانیه)، گرفتنِ تازه پس‌زمینه با نوارِ «در حالِ گرفتن…»، کادرِ قرمزِ ماندگارِ علت + «دوباره»، `total_saved`.
  `render_service.py`: `ClientTimeout(total=20, connect=8)`. `render_logs.py` `/logs/fetch`: سرویس‌ها موازی (Semaphore 6، هر کدام ۲۵ ثانیه، timeout = خطای همان سرویس).
  `SettingsView.tsx`: نشانِ هر کلید از `providerKeyStates` (✓ / ✕ با خطای واقعی در title / آزموده نشده / بی‌کلید). `NotificationSettingsPanel.tsx`: کانالِ روشنِ
  بی‌تنظیمات حلقهٔ قرمز + «⛔ روشن است ولی هیچ … فرستاده نمی‌شود» با نامِ متغیرها — کلید خودکار خاموش نمی‌شود (انتخابِ ذخیره‌شدهٔ مالک؛ با تنظیمِ SMTP خودش کار می‌کند).
  `ai_manager.py`: `_schedule_usage_log` (ارجاعِ task نگه داشته می‌شود)؛ ثبتِ فراخوانیِ شکست‌خورده (status=error، متنِ خطا) و هر دو مسیرِ OAuth.
  `ai_usage.py` `/summary`: زمان‌ها با `Z` + `first_request_at`؛ `AIUsagePanel.tsx`: زمانِ بی‌منطقه = UTC، «📅 قدیمی‌ترین ثبت» و توضیحِ برابریِ بازه‌ها.
- **[VERIFY]** `tests/test_pm_ins_0011_usage_and_settings.py` (۵ تست: ثبتِ موفق، ثبتِ شکست + raise، ثبتِ OAuth، `Z` در summary، سقفِ timeout ِ نشستِ Render)؛ pytest ۸۵۴ سبز،
  next build سبز، `check_frontend_api` ۰ نامنطبق. Chromium محلی: «لاگ رندر» در ۱٫۳ ثانیه کادرِ «لاگ از Render خوانده نشد: کلید API رندر یافت نشد» (محلی کلید نیست)؛
  کانالِ ایمیلِ روشن و بی‌SMTP (پاسخِ شبیه‌سازی‌شده) کادرِ قرمز. نشانِ کلیدها همان منطقِ سنجیده‌شدهٔ PM-INS-0010 است.
- **[TODO]** مالک: پس از دیپلوی «مصرف AI» را دوباره ببینید؛ اگر «قدیمی‌ترین ثبت» امروز است، ردیف‌های قدیمی‌تر در `ai_logs` نیستند (احتمالاً پایگاه‌داده تازه شده یا ثبت تازه آغاز شده).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Chromium

## 2026-11-16 (۳۸) — فوری PM-INS-0012 (دورِ دوم): پذیرشِ زندهٔ «عامل» — ورود درست شد، ولی عدد «۰» بود؛ صبر تا رسیدنِ داده

- **[OWNER]** برگهٔ فوریِ PM-INS-0012 (بند ۱۲ «عامل» و «ضبط»): پذیرش = کارِ فقط‌خواندنیِ «از منو به آرشیو برو و تعدادِ گفت‌وگوها را بگو» با Gemini Flash و
  DeepSeek موفق شود و عددِ درست را بگوید. دورِ قبل (کامیت 4c59a18) `partial` بود چون زنده سنجیده نشده بود.
- **[FINDING]** سنجشِ زنده روی production با نشستِ ناظر (`/api/auth/supervisor-session` ⇒ bearer، Origin = فرانت، `use_session`، میزبانِ API مجاز — همان بدنه‌ای که
  `BrowserAgentPanel` می‌فرستد): هر دو مدل **وارد شدند** («🔑 با نشستِ واردشدهٔ خودِ شما … وارد شد») و `done` شدند، ولی هر دو گفتند «۰ گفت‌وگو، ۰ مناظره».
  دادهٔ واقعی (`/api/assistant/conversations` و `/api/debate/`): **۱ گفت‌وگو، ۲ مناظره** (نه ۳ — پس از یکی‌سازیِ مناظره‌های تکراری در PM-INS-0007). عکسِ گامِ آخرِ
  همان اجرا «۱ / ۲» را نشان می‌داد: کلیکِ منو مسیرِ سمتِ کاربر (Next) است و `/archive` داده را با fetch **بعد از** `domcontentloaded` می‌گیرد؛ عامل پیش از رسیدنِ
  داده مشاهده می‌کرد و صفرهای اولیهٔ کارت‌ها را می‌خواند. `wait_for_load_state("networkidle")` هم کمکی نمی‌کند (پس از ناوبریِ سمتِ کاربر فوراً برمی‌گردد).
- **[CHANGE]** `backend/app/services/browser_agent.py`: `_NetWatch` درخواست‌های در جریانِ صفحه را می‌شمارد (مسدودشده‌ها `requestfailed`)؛ `settle()` تا ۵۰۰ms سکوتِ
  شبکه صبر می‌کند، با سقفِ `BROWSER_AGENT_SETTLE_MS` (پیش‌فرض ۶ ثانیه، برای polling/stream) — پس از شروع و پس از هر کار جز `wait`.
  `frontend/src/app/archive/page.tsx`: کارت‌های آمار تا پایانِ بارگذاری «…» نشان می‌دهند، نه «۰» ِ گمراه‌کننده (برای عامل و برای انسان).
- **[VERIFY]** `tests/test_browser_agent_settle_pm_ins_0012.py` (۲ تست، Chromium ِ واقعی: صفحه‌ای که با کلیک pushState می‌کند و داده را ۱٫۵ ثانیه بعد می‌گیرد —
  بی‌تغییر قرمز «خالی»، با تغییر «گفت‌وگو: 1»؛ و سقفِ زمانِ settle وقتی شبکه آرام نمی‌شود). pytest ۸۵۶ سبز (۶ شکستِ `PIL._imaging` محیطیِ سندباکس بود، با نصبِ
  Pillow رفع؛ بی‌ربط به این تغییر)، next build سبز. پذیرشِ زنده **پس از دیپلوی** تکرار می‌شود؛ «🎬 ضبط» به کلیکِ واقعیِ مالک در مرورگر نیاز دارد (انتخاب‌گرِ اشتراکِ
  صفحه در Chromium ِ بی‌سر سنجیدنی نیست).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + اجرای زندهٔ عامل روی production

## 2026-11-16 (۳۹) — فوری PM-INS-0014: سینکِ خودکارِ همهٔ پروژه‌های GitHub، بی‌سقفِ ۱۰۰ فایل، برچسبِ خصوصی از خودِ GitHub

- **[OWNER]** برگهٔ فوریِ PM-INS-0014 (G4/G6 «هاب همهٔ پروژه‌ها»): (۱) سینک خودکار نیست — قرآن پیش از کلیکِ دستی ۷ فایل داشت، بعد «99 فایل بروزرسانی شد · 102 فایل»؛
  برای هر ۹ مخزن سینک با هر کامیتِ main + «آخرین سینک: …» روی کارت + هشدارِ عقب‌افتادگی؛ (۲) برچسب پس از سینک از «🔒 خصوصی» به «🌐 عمومی» رفت؛ (۳) ۱۰۲ فایل
  مشکوک به سقف — «N از M» با دلیل؛ (۴) همین را برای بقیهٔ ۸ مخزن بسنجید. پذیرش: کامیتِ تازه بی‌کلیک ظرفِ چند دقیقه دیده شود؛ برچسب درست؛ تعداد برابر یا با توضیح.
- **[FINDING]** (۱) «سینک خودکار» فقط تیکی در `extra_data.sync_settings` بود؛ **هیچ کدی آن را اجرا نمی‌کرد**. (۳) `import_repository` سقفِ ثابتِ ۱۰۰ فایل (۳۳ بک‌اند/۳۳
  فرانت/۳۳ بقیه) داشت و بی‌صدا بقیه را دور می‌ریخت؛ فایلِ حذف‌شده در GitHub هم هرگز این‌جا حذف نمی‌شد. `save_imported_project` کلِ `extra_data` را بازنویسی می‌کرد
  (تنظیماتِ سینک و `cached_structure` پاک می‌شدند). (۲) برچسب همان `private` ِ پاسخِ `GET /repos/{o}/{r}` ِ GitHub است: پس از سینکِ ساعتِ ۱۴:۳۴ برای
  `quran-web-app-v1` (و `Detective-1`) مقدارِ `false` ذخیره شد — یعنی **خودِ GitHub این دو مخزن را عمومی گزارش کرده**؛ برچسبِ قبلی «خصوصی» از سینکِ قدیمی‌تر بود.
  (۴) سنجشِ production (فقط‌خواندنی، نشستِ ناظر) — فایل در AI Creator / فایل‌های فیلترشدهٔ درختِ ذخیره‌شده / آخرین سینک: detective_1 ۹۹/۱۱۹ (۶ ژوئن)،
  quran ۱۰۲/۳۸۸ (امروز)، lifemanager ۵۳/۵۳ (۲۰ مه)، detective ۱۰۰/۲۲۱ (۹ مه)، video_processor ۷/۷ (۳۰ مارس)، project_management ۱۱۳/۱۴۴ (۱۸ مه؛ مخزنِ واقعی
  ~۸۳۰ فایلِ متنی)، trading_system ۹۶/۱۴۴ (۲۱ مارس)، language ۱۶/۱۶ (۵ فوریه)، allin1 ۱۴۴/۱۵۵ (۲۰ فوریه، ۱۲ فایلِ دیگر دیگر در درخت نیستند).
- **[CHANGE]** `services/github_autosync.py` (تازه): حلقه هر ۳ دقیقه برای هر `github_import` آخرین کامیتِ شاخهٔ پیش‌فرض (`get_branch_head`) و `private` را از GitHub
  می‌خواند؛ کامیتِ تازه ⇒ سینکِ افزایشی (sha ِ بی‌تغییر ⇒ بی‌دانلود). `main.py` حلقه را بالا می‌آورد/می‌بندد. `services/github_import.py`: سقف ⇒ `GITHUB_IMPORT_MAX_FILES`
  (۱۵۰۰) + `GITHUB_IMPORT_MAX_BYTES` (۴۰ مگ)، فایل‌های مهم و کد اول؛ `sync_report` با شمارِ هر دلیلِ رد؛ درخت از همان sha ِ کامیت؛ حذف‌ها اعمال (فقط درختِ کامل و
  بی‌برش) و در `github_sync.history` با کامیت و فهرستِ افزوده/تغییر/حذف ثبت؛ `extra_data` ادغام می‌شود نه بازنویسی. `routes/github_import.py`: «🔄 سینک از GitHub» همان
  مسیر (`force`) و خروجیِ +/~/−، «N از M»؛ `POST /api/github/imported-sync-all` (پشتِ دیوارِ ورود). فرانت: `components/GithubSyncBadge.tsx` روی کارتِ `/projects` و
  سرِ `/projects/[id]` («آخرین سینک: … · N از M فایل (نیامده: …)»، قرمز اگر عقب/خطا)؛ کارتِ «فایل» «N از M» و «دسترسی (طبقِ GitHub)» با زمانِ بررسی.
- **[VERIFY]** `tests/test_github_autosync_pm_ins_0014.py` (۲ تست، GitHub ِ ساختگی): ۱۵۱ فایل بی‌سقف، `.png` با دلیل، بی‌کامیت ⇒ صفر دانلود، کامیتِ تازه ⇒ فقط ۲ فایلِ
  عوض‌شده دانلود + ۱ حذف + تاریخچه، `sync_settings` می‌ماند، `private` از GitHub؛ سقفِ تنظیم‌شده صریح گزارش می‌شود. pytest ۸۵۸ سبز، next build سبز.
  پذیرشِ زنده («کامیتِ تازه ظرفِ چند دقیقه») پس از دیپلوی سنجیدنی است — اولین دورِ حلقه ۶۰ ثانیه پس از بالا آمدن.
- **[TODO]** مالک: GitHub مخزن‌های `quran-web-app-v1` و `Detective-1` را **عمومی** گزارش می‌کند؛ اگر باید خصوصی باشند، در تنظیماتِ GitHub ِ همان مخزن عوضش کنید —
  برچسب این‌جا دورِ بعد خودش درست می‌شود. اولین سینکِ کاملِ ۹ مخزن پس از دیپلوی چند دقیقه طول می‌کشد (حدود ۲٬۰۰۰ فایل، یک‌بار).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + سنجشِ فقط‌خواندنیِ production

## 2026-11-16 (۴۰) — فوری PM-INS-0015 (امنیت): پیش‌نمایشِ «بازرس ویژه» دیگر هم‌origin ِ AI Creator نیست

- **[OWNER]** برگهٔ فوریِ PM-INS-0015: پیش‌نمایش از `/api/render/inspector/proxy/<id>/` روی همان origin ِ `ai-creator-frontend` اجرا می‌شود؛ در localStorage کلیدهای
  quran.* کنارِ `pm.auth.token` ⇒ هر JS ِ پروژهٔ پیش‌نمایش توکنِ مالک را می‌خواند. خواسته: origin ِ جدا (یا sandbox بی‌allow-same-origin)، توکن به کوکیِ HttpOnly، پاک‌کردنِ
  فقط quran.*. پذیرش: localStorage ِ AI Creator فقط کلیدهای خودش؛ از داخلِ iframe `window.parent.localStorage` در دسترس نباشد.
- **[FINDING]** درست است: Next همهٔ `/api/*` را به بک‌اند rewrite می‌کند، پس سندِ پروکسی هم‌origin ِ برنامه بود و iframe `sandbox="… allow-same-origin …"` داشت.
  آزمایشِ Chromium (سرورِ کوچکِ محلی): با CSP `sandbox` بی‌allow-same-origin، `window.parent.localStorage` ⇒ SecurityError ✓، ولی localStorage ِ خودِ سند هم
  SecurityError می‌دهد و فایل‌های JS ِ سند کوکیِ Strict/Lax را **نمی‌فرستند** (فقط `SameSite=None; Secure`) — پس بلیتِ پیش‌نمایش باید None شود و storage shim لازم است.
- **[CHANGE]** `routes/render_logs.py`: `PROXY_SANDBOX_CSP` روی همهٔ پاسخ‌های پروکسی (HTML، فایل‌ها، صفحهٔ خطا)؛ `_inject_storage_shim` اولین چیزِ `<head>`.
  `routes/auth.py` preview-ticket ⇒ `samesite: none`؛ `lib/previewTicket.ts` کوکی `samesite=none; secure` روی https. iframe در `projects/[id]/page.tsx` بی‌allow-same-origin
  (+ modals/downloads). `lib/auth.tsx`: `purgeForeignPreviewKeys` فقط `quran.*`. خواندن‌های مستقیمِ iframe (`contentDocument`) همه در try/catch بودند و نشانیِ صفحه با
  postMessage ِ اسکریپتِ پروکسی می‌آید — آن‌ها کار می‌کنند؛ تشخیصِ «صفحهٔ سفید» و عکسِ DOM ِ iframe دیگر ممکن نیست (عکس از مسیرِ سرور می‌رود).
- **[VERIFY]** `tests/test_preview_sandbox_pm_ins_0015.py` (۴ تست: CSP بی‌allow-same-origin روی HTML و فایل، shim پیش از اسکریپتِ صفحه، iframe/کوکی/پاک‌سازی)؛ آزمایشِ
  Chromium ِ محلی برای parent-LS=SecurityError، shim=ok و رسیدنِ کوکیِ None. pytest سبز، next build سبز.
- **[TODO]** انتقالِ `pm.auth.token` به کوکیِ HttpOnly انجام **نشد**: فرانت API را مستقیم روی origin ِ بک‌اند (`NEXT_PUBLIC_API_URL`) صدا می‌زند؛ کوکی آن‌جا شخصِ ثالث است و
  Chrome/Safari مسدودش می‌کنند. شرط: همهٔ فراخوانی‌ها از مسیرِ نسبیِ `/api` (rewrite ِ Next) بروند، بعد کوکیِ HttpOnly + محافظتِ CSRF. با sandbox، مسیرِ حمله‌ای که برگه گفت بسته است.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + آزمایشِ Chromium

## 2026-11-16 (۴۱) — فوری PM-INS-0016 (تکمیلِ ۱۴ با شاهد): file_count ِ ۰ و هشدارِ «بیش از ۱ روز»

- **[OWNER]** برگهٔ PM-INS-0016: «آخرین سینکِ» ۸ مخزن ۵ تا ۹ ماه پیش بود؛ `files/file_count` در `/api/github/imported` برای همه ۰؛ سینکِ خودکار برای هر ۹ مخزن + «آخرین سینک»
  روی کارت + هشدارِ قرمز اگر بیش از ۱ روز عقب است. مالک عمداً سینکِ دستی نزد تا کارِ خودکار سنجیده شود.
- **[FINDING]** سینکِ خودکار همان کارِ (۳۹) است و روی production کار می‌کند — بی‌هیچ کلیکی پس از دیپلوی: project_management ۸۳۵ از ۸۴۶، allin1 ۱۱۲۱ از ۱۱۴۸،
  trading_system ۱۱۰۳ از ۱۲۰۹، language ۴۸۵ از ۵۰۶، detective ۷۱۳ از ۷۴۳، video_processor ۲۶۹ از ۲۹۰ (سه مخزنِ دیگر در همان دورِ اول). `file_count` ِ فهرست از
  `Project.to_dict()` می‌آمد که فایل‌ها را نمی‌شمارد.
- **[CHANGE]** `routes/github_import.py` `GET /imported`: `file_count` با یک group-by روی `project_files`. `GithubSyncBadge.tsx`: قرمز «⚠️ بیش از ۱ روز بی‌بررسی» اگر
  `last_checked_at` کهنه‌تر از ۲۴ ساعت است (حلقه هر ۳ دقیقه بررسی می‌کند؛ کهنه‌بودن یعنی حلقه یا GitHub از کار افتاده).
- **[VERIFY]** تستِ `test_list_reports_real_file_count`؛ pytest و next build سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + سنجشِ زندهٔ production

## 2026-11-16 (۴۲) — PM-INS-0016 (ادامه): rate limit ِ GitHub در اولین سینکِ کامل؛ فایلِ دانلودنشده دیگر گم نمی‌شود

- **[FINDING]** اولین دورِ سینکِ کامل حدود ۴٬۵۰۰ فایل را یک‌جا گرفت و سقفِ ۵٬۰۰۰ درخواست در ساعتِ توکنِ GitHub پر شد (۱۶:۰۰ UTC: همه «دسترسی ممنوع - Rate limit»).
  quran، Detective-1 و Lifemanager پس از بازشدنِ سقف (کمتر از یک ساعت) سینک می‌شوند. ایرادِ واقعیِ پنهان: فایلی که دانلودش شکست می‌خورد sha ِ تازه را در درخت
  می‌گرفت و کامیت «سینک‌شده» ثبت می‌شد ⇒ آن فایل **هرگز** دوباره گرفته نمی‌شد.
- **[CHANGE]** `services/github_import.py`: `failed_paths`؛ sha ِ آن‌ها در درخت `None`؛ با هر دانلودِ شکست‌خورده `last_synced_sha` جلو نمی‌رود، `behind=true` و خطای
  «N فایل دانلود نشد — دورِ بعد دوباره» (نشانِ قرمز). دورِ بعد فقط همان‌ها گرفته می‌شوند.
- **[VERIFY]** `test_failed_downloads_are_retried_next_round` (۵۱ شکست ⇒ دورِ بعد دقیقاً ۵۱ دانلود ⇒ ۱۵۱ فایل، کامیت ثبت)؛ pytest و next build سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + سنجشِ زندهٔ production

## 2026-11-16 (۴۳) — فوری PM-INS-0017: تست Deploy با نتیجه، سربرگِ Detective-1، طبقه‌بندیِ سؤالِ ساده

- **[OWNER]** برگهٔ PM-INS-0017 (وارسیِ ۲۱:۰۰ دبی، `/projects/gh_mahdighandi1989_detective_1`): ✓ نمودارِ معماری، ✓ هشِ آخرین کامیت، ✓ Duplicates. ایرادها:
  (۱) «🧪 تست Deploy» هیچ پنجره/پیام/نتیجه‌ای نشان نمی‌دهد — باید نتیجهٔ تستِ اتصالِ Render (سرویس‌های پروژه، آخرین دیپلوی، خطا) را نشان دهد. (۲) سربرگ متنِ خامِ
  یک پرامپتِ بلند با علامت‌های markdown را نشان می‌دهد و در ۹۷۴px دکمه‌ها را له و یکی را بیرون می‌برد — خلاصه/یک‌خطی + «بیشتر». (۳) «هش آخرین commit چیست» باز
  «درخواست اقدام» شد و deepseek-chat (عامل) با ۱۸ هزار توکن جواب داد.
- **[FINDING]** (۱) دکمه `POST /deploy/test` را صدا می‌زد که در واقع `trigger_render_deploy` است — یعنی «تست» دیپلویِ واقعی راه می‌انداخت و نتیجه فقط یک toast ِ ۵ ثانیه‌ای بود.
  (۲) `project.description` خام در `<p>` و ردیفِ دکمه‌ها `flex` ِ بی‌wrap. (۳) پیش‌طبقه‌بندِ PM-INS-0007 درست کار می‌کند (`is_simple_info_question("هش آخرین commit چیست")`
  = True) ولی «ساختارمندسازیِ پرامپت» ِ فرانت پیش از ارسال متن را به یک پرامپتِ بلندِ چندخطی تبدیل می‌کند، پس سرور هرگز سؤالِ خام را نمی‌دید.
- **[CHANGE]** (۱) `routes/project_memory.py`: `GET /{id}/deploy/diagnose` (فقط‌خواندنی؛ کلید، سرویس‌های ذخیره‌شده یا هم‌نام/هم‌مخزن، آخرین دیپلوی/کامیت/خطای هر کدام).
  `projects/[id]/page.tsx`: دکمه پنجرهٔ «نتیجهٔ تست اتصالِ Render» را باز می‌کند؛ دیپلویِ واقعی (`testRenderDeploy`، بی‌تغییر) دکمهٔ «🚀 اجرای Deploy واقعی» در همان پنجره —
  چیزی حذف نشد. (۲) `summarizeDescription`: اولین خطِ معنادار (تیترها و «یادداشت برای مدل» رد)، بی‌markdown، ≤۱۶۰ نویسه؛ متنِ کامل در `<details>` «بیشتر»؛ سربرگ و دکمه‌ها
  `flex-wrap`. (۳) فرانت `original_message` (متنِ خام) را کنارِ پیامِ ساختارمند می‌فرستد؛ `render_logs._apply_quick_question_override` اگر خام سؤالِ ساده باشد (و ریپلای نباشد)
  همان را جایگزین می‌کند ⇒ QUESTION بی‌فراخوانیِ طبقه‌بند و بی‌سوئیچ به عامل.
- **[VERIFY]** `tests/test_pm_ins_0017_deploy_diag_and_quick_question.py` (۵ تست: سرویس‌ها + آخرین دیپلوی + خطا و **هیچ trigger_deploy**، بی‌کلید، سرویس‌های ذخیره‌شده، جایگزینیِ
  خام، دست‌نخوردنِ درخواستِ واقعی/ریپلای). pytest ۸۶۹ سبز، next build سبز. Playwright روی build ِ محلی در ۹۷۴px با API ِ ساختگی: `scrollWidth`=۹۷۴ (بی‌سرریز)، سربرگِ یک‌خطی +
  «بیشتر»، پنجرهٔ نتیجه با دو سرویس. روی production پس از دیپلوی سنجیده نشده.
- **[REVERT]** همین کامیت را revert کنید؛ endpoint ِ قدیمیِ `/deploy/test` دست‌نخورده است.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build + Playwright محلی

## 2026-11-16 (۴۴) — فوری PM-INS-0018 (بخشی): «🔍 تشخیص» از نشانیِ واقعیِ پیش‌نمایش؛ دکمه‌های تحلیل همیشه

- **[OWNER]** برگهٔ PM-INS-0018 (وارسیِ ۲۱:۳۰ دبی، بازرس ویژهٔ quran-web-app-v1): (۱) پیش‌نمایش روی `quran-web-app-8rwy.onrender.com` بالاست ولی «🔍 تشخیص» می‌گوید «URL
  پیش‌نمایش پروژه تنظیم نشده». (۲) خوداصلاحی خودکار نیست — حالتِ «🩹 خوداصلاح» (روشن/خاموش) که با هر خطای تازهٔ پیش‌نمایش خودکار تحلیل + پیشنهادِ diff بدهد و در چت
  ثبت کند؛ دکمه‌های «تحلیل خطاها / بررسی امنیت / یافتن باگ» پس از شروعِ چت پنهان‌اند. (۳) پیامی قدیمی در تاریخچه «مدل Claude: Claude 3.5 Sonnet» می‌گوید — نامِ مدلِ
  واقعی را از پیکربندی بخوانید.
- **[FINDING]** (۱) `GET /inspector/debug-bridge` فقط `project.deploy_url/preview_url` را می‌خواند که برای پروژه‌های GitHub خالی است؛ اسکرین نشانی را از
  `/api/render/services/by-project` می‌گیرد. (۲) دکمه‌های سریع داخلِ `inspectorChatMessages.length === 0` بودند. (۳) برچسبِ مدلِ پیام‌ها در UI از `model_id` ِ ذخیره‌شدهٔ
  همان پیام است (نه متن)؛ «Claude 3.5 Sonnet» درونِ **متنِ** پیامِ قدیمی است (خودمعرفیِ اشتباهِ مدل که پیش‌تر با system prompt مهار شد).
- **[CHANGE]** (۱) `render_logs._resolve_bridge_preview_url` + پارامترِ `preview_url` در debug-bridge؛ فرانت نشانیِ همان پیش‌نمایش را می‌فرستد. (۲) ردیفِ دکمه‌های سریع
  همیشه نمایان (sticky بالای چت). (۳) تاریخچهٔ تولیدی بازنویسی نشد (خطِ قرمز).
- **[VERIFY]** `tests/test_pm_ins_0018_bridge_preview_url.py` (۳ تست)؛ pytest و next build سبز.
- **[TODO]** حالتِ «🩹 خوداصلاح» (تشخیصِ خودکارِ خطای تازهٔ کنسول/لایهٔ خطا ⇒ تحلیل ⇒ پیشنهادِ diff ⇒ تأییدِ مالک) — کارِ بزرگ‌تری است و در این دور انجام **نشد**.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-16 · pytest + next build

## 2026-11-17 (۴۵) — فوری PM-INS-0018 (تکمیل): حالتِ «🩹 خوداصلاح» ِ بازرس ویژه

- **[OWNER]** همان برگهٔ PM-INS-0018، بندِ (۲) که در (۴۴) باز ماند: «خوداصلاحیِ دائمی» — حالتِ «🩹 خوداصلاح» (روشن/خاموش) که با هر خطای تازه در پیش‌نمایش
  خودکار تحلیل و پیشنهادِ اصلاح (diff) بدهد و در چت ثبت کند؛ اعمال با تأییدِ مالک یا برگهٔ فوری در «نظارت و سرکشی».
- **[FINDING]** زنجیرهٔ لازم تکه‌تکه بود: رویدادهای `error`/`console-error`/`error-overlay` در `handleBridgeEvent` به چت می‌رسیدند؛ تحلیل فقط دستی
  (`/inspector/investigate` با انتخابِ مدل) و `/inspector/analyze-error` diff نمی‌داد؛ اعمال از مسیرِ `/inspector/fix` (شاخه + PR) با پنجرهٔ انتخابِ مدل.
- **[CHANGE]** بک‌اند: `services/self_heal.py` (امضای پایدارِ خطا، پیدا کردنِ owner/repo، انتخابِ فایل‌ها از stack/نامِ فایل — نامِ ساخته‌شدهٔ هش‌دار هم —،
  پرامپت، خواندنِ تحمل‌پذیرِ JSON/بلوکِ diff) + `POST /api/render/inspector/self-heal/propose` در `render_logs.py` (فقط پیشنهاد؛ مدل = انتخابِ چت یا اولین مدلِ
  فعالِ فهرستِ بررسی). فرانت `projects/[id]/page.tsx`: کلیدِ «🩹 خوداصلاح» در ردیفِ دکمه‌های سریع (localStorage برای هر پروژه)؛ خطای تازه ⇒ `runSelfHeal`
  (یکی‌یکی، همان خطا ۱۰ دقیقه دوباره نه، ۱۵ لاگِ آخرِ کنسول + نشانیِ پیش‌نمایش) ⇒ پیامِ «پیشنهادِ اصلاح» با diff در چت و تاریخچهٔ سشن؛ دکمهٔ «✅ اعمال با تأیید»
  همان پنجرهٔ «🔧 اصلاح» را با گزارش و فایل‌ها پر می‌کند (تأیید ⇒ شاخه + PR، بی‌تأیید هیچ کامیتی)؛ «⚡ برگهٔ فوری» برگهٔ فوری روی بُردِ «نظارت و سرکشیِ» همین
  برنامه با `page=/projects/<id>` می‌سازد (بُردِ سرورِ خودِ پروژه‌های دیگر از این‌جا فقط‌خواندنی است و توکنِ نوشتن ندارد). چیزی حذف نشد.
- **[VERIFY]** `tests/test_pm_ins_0018_self_heal.py` (۶ تست: امضا، owner/repo، انتخابِ فایل از stack، پارسِ JSON و diff ِ خام، propose ِ بی‌شبکه بی‌اعمال، سیم‌کشیِ
  endpoint و فرانت). pytest ۸۷۸ سبز، `check_frontend_api` ۰ بی‌مسیر، next build سبز. روی production و با خطای واقعیِ پیش‌نمایش پس از دیپلوی سنجیده **نشده**.
- **[REVERT]** همین کامیت را revert کنید؛ مسیرهای قبلیِ بررسی/اصلاح دست‌نخورده‌اند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + next build


## 2026-11-17 (۴۶) — ناظرِ خودکار، اجرای ۱۱: سنجشِ زندهٔ PM-INS-0018 + هشدارِ دیسک

- **[FINDING]** برگهٔ PM-INS-0018 پس از دیپلوی ِ 104b998 روی production سنجیده شد: «🔍 تشخیص» با `preview_url` واقعی ⇒ `deployed_has_bridge: true`؛ کلیدِ «🩹 خوداصلاح» و
  دکمه‌های سریع بالای چتِ پُر دیده شد؛ `self-heal/propose` با خطای آزمایشی فایل‌ها را از GitHub خواند و بی‌شاهد diff نساخت (`confidence: low`).
- **[FINDING]** دیسکِ بک‌اند ۸۰٫۴٪ پر (۱۸۳ مگابایت آزاد؛ DB ۴۸۱ مگابایت، `tasks.json` ۱۲۷ مگابایت) ⇒ `docs/supervisor/OPEN_ITEMS.md` #۶.
- **[FINDING]** کاهشِ منو (۱۱⇒۹) و دکمه‌های صفحه (۴۶۷⇒۴۳۴) در `inventory.py` از ادغامِ صفحه‌ها (ViewHub) است، نه حذفِ قابلیت؛ هیچ مسیرِ API کم نشده.
- **[DECISION]** دادهٔ production حذف یا بایگانی نشد (خطِ قرمز)؛ تصمیمِ دیسک با مالک.
- **[CHANGE]** فقط مستندات: RUNLOG (اجرای ۱۱)، OPEN_ITEMS (#۶)، runs.jsonl، INVENTORY؛ جوابِ برگهٔ ۱۸ (`fixed` با عکس). کدِ محصول دست نخورد.
- **[VERIFY]** pytest ۸۷۸ قبول / ۴ skip؛ next build سبز.
- **[REVERT]** همین کامیت را revert کنید (فقط مستندات).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + next build


## 2026-11-17 (۴۷) — فوری PM-INS-0019: Bridge ِ پیش‌نمایش، دکمه‌های گیج‌کننده، طوفانِ درخواست، هویتِ مدل

- **[OWNER]** برگهٔ فوریِ PM-INS-0019 (بند ۱۲، پروژهٔ quran-web-app-v1)، هشت بند: ۱) Bridge هرگز وصل نمی‌شود؛ ۲) «نسخه قدیمی v1.0» در حالی که پروکسی v2.4 دارد؛
  ۳) برچسب‌های وضعیت که کارِ معکوس می‌کنند + تأییدِ پیش از commit در ریپوی پروژه + راهنما؛ ۴) ورود در پیش‌نمایش (sandbox بی‌allow-same-origin) و اندازهٔ کوچک؛
  ۵) ۸۸ درخواستِ `executions/active` در ۲۰ ثانیه؛ ۶) مدل خودش را «Claude 3.5 Sonnet» می‌نامد؛ ۷) مثبتِ کاذبِ تأیید و پاسخِ انگلیسیِ عامل؛ ۸) ضبط پس از رفعِ ۱.
- **[FINDING]** ۱) `str.replace("__BRIDGE_WS_URL__", url)` همهٔ رخدادها را عوض می‌کند، از جمله نگهبانِ `WS_URL === '__BRIDGE_WS_URL__'` ⇒ `WS_URL === '<url>'` همیشه
  درست ⇒ `return` پیش از `new WebSocket` در هر سه قالب (HTML، JS، کامپوننتِ Next). جدا از آن، بازرسی که بعد از Bridge وصل شود `peer_connected` نمی‌گرفت.
  ۲) regex ِ نسخه فقط `// Version:` را می‌خواند؛ قالبِ HTML `<!-- Version: 2.4 -->` دارد ⇒ «1.0» ⇒ و «آپدیتِ خودکار» در هر بررسیِ وضعیت بی‌خبر commit می‌کرد.
  ۵) در `ExecutingPromptsPanel` تابعِ fetch به `previousExecutions` وابسته بود که هر fetch عوضش می‌کرد ⇒ effect دوباره ⇒ fetch ِ فوری (حلقه به سرعتِ شبکه).
  ۷) `<button>` ِ بی‌type خارج از فرم هم `type==='submit'` گزارش می‌شود ⇒ تبِ ناوبری «ارسال» شمرده می‌شد.
- **[CHANGE]** بک‌اند `render_logs.py`: نگهبانِ قالب‌ها `!/^wss?:[/][/]/.test(WS_URL)`، `INSPECTOR_BRIDGE_VERSION` ۲٫۵، regex ِ نسخه `(?://|<!--)`، دلیلِ تازهٔ
  needs_update برای نگهبانِ خراب، `_heal_bridge_self_guard` در پاسخِ HTML و JS ِ پروکسی (فقط literal ِ مقایسه را `__unset__` می‌کند)، `peers` در پیامِ `registered`.
  `cloud_code_service._build_system_blocks(…, model)` یک بلوکِ «هویتِ مدل» با شناسهٔ واقعی (پس از پرامپتِ کاربر). `browser_agent.py`: `submits` فقط با فرمِ واقعی؛
  قاعدهٔ زبانِ فارسی در SYSTEM. فرانت `projects/[id]/page.tsx`: `peers>0` ⇒ متصل؛ «آپدیتِ خودکار» قرنطینه (پرچمِ `BRIDGE_AUTO_UPDATE_QUARANTINED`، کدِ قبلی سرِ جا،
  فقط پیام)؛ `confirm` با نامِ فایل برای نصب/حذف/آپدیت؛ برچسبِ وضعیت جدا از دکمهٔ عمل برای «رصد لاگ» و «Bridge» + `<details>` راهنما؛ ⛶ تمام‌صفحه (Esc) و ↗ پنجرهٔ جدا.
  `ExecutingPromptsPanel`: ref + یک تایمرِ خودزمان‌بند (≥۵ ثانیه، backoff ۱۰/۳۰، توقف در تبِ پنهان)؛ `PromptManager` ۳⇒۶ ثانیه و توقف در تبِ پنهان. چیزی حذف نشد.
- **[DECISION]** بند ۴: پیش‌نمایشِ داخلی sandbox ِ بی‌allow-same-origin می‌ماند (امنیتِ PM-INS-0015)؛ راهِ امنِ ورود = پنجرهٔ جدا روی origin ِ خودِ سایت (Bridge ِ ترمیم‌شده
  از آن‌جا هم به چت وصل می‌شود). زیردامنهٔ جدا برای پیش‌نمایش نیازمندِ DNS/سرویسِ تازه است ⇒ با مالک.
- **[VERIFY]** `tests/test_pm_ins_0019_bridge.py` (۵ تست). pytest ۸۸۳ سبز / ۴ skip؛ next build سبز. روی production با مرورگرِ واقعی (پشتِ ورودِ گوگل) سنجیده **نشده**؛
  بندِ ۸ (ضبط) و شمارشِ درخواست‌ها پس از دیپلوی باید زنده سنجیده شود. Bridge ِ ریپوی quran-web-app-v1 هنوز ۲٫۴ است: پروکسی ترمیمش می‌کند، ولی پنجرهٔ جدا تا آپدیت (با دکمه و تأییدِ مالک) وصل نمی‌شود.
- **[TODO]** پس از دیپلوی: «WS: متصل» در پیش‌نمایش، شمارِ `executions/active` در ۲۰ ثانیه (انتظار ≤۴)، و یک ضبطِ کوتاه با لاگِ کلیک.
- **[REVERT]** همین کامیت را revert کنید.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + next build

## 2026-11-17 (۴۸) — فوری PM-INS-0021: Bridge ِ قرآن در بیلدِ production خاموش بود — پیش‌نمایش روشنش می‌کند

- **[OWNER]** (هماهنگ‌کننده، ۱۰:۴۰ دبی) پس از a1e02e5 هنوز «WS: منتظر Bridge»؛ ریشهٔ دوم: اسکریپتِ ۲٫۴ ِ قرآن با `if ('%VITE_ENABLE_INSPECTOR_BRIDGE%' !== 'true') return;`
  شروع می‌شود و WS_URL فقط از `window.__INSPECTOR_WS_URL__` می‌آید. خواسته: پروکسی نگهبان را خنثی و نشانی را پیش از اسکریپت ست کند (بی‌کامیت در ریپوی قرآن)، «🔍 تشخیص» همین را بگوید، بررسیِ هر ۹ پروژه.
- **[FINDING]** HTML ِ واقعیِ https://quran-web-app-8rwy.onrender.com (۳۷٬۵۲۸ بایت) خطِ ۱۸۶ همان نگهبان را دارد (توکنِ Vite جایگزین نشده) و خطِ ۲۰۷ `WS_URL = window.__INSPECTOR_WS_URL__ || ''`.
  بررسیِ ۹ پروژه (HTML ِ زندهٔ فرانتِ هر کدام): Bridge دارند ۳ — quran v2.4 (خاموش در بیلد، نشانی از window)، video-processor v2.4 و trading-system v2.2 (نشانیِ ثابتِ wss)؛ بی Bridge ۶ —
  project-management، language، detective، ALLIN1، Lifemanager (نشانیِ فرانت در اتاق فرمان ثبت نیست؛ با نشانیِ Render سنجیده شد)، Detective-1.
- **[CHANGE]** `render_logs.py`: `analyze_bridge_html` (حضور، نسخه، خاموشی در بیلد، منبعِ نشانیِ WS)؛ `_enable_project_bridge` در پروکسیِ پیش‌نمایش (فقط نمای مالک؛ سایتِ عمومی و ریپو دست نمی‌خورند):
  `'%VITE_ENABLE_INSPECTOR_BRIDGE%'` ⇐ `'true'` و `window.__INSPECTOR_WS_URL__` اولِ `<head>`؛ «🔍 تشخیص» (`debug-bridge`) حالا «⚠️ Bridge در بیلدِ production خاموش است (VITE_ENABLE_INSPECTOR_BRIDGE)…» می‌گوید
  نه «✅ اسکریپت موجود است»؛ `GET /api/render/inspector/bridge-survey` (همین بررسی برای همهٔ پروژه‌های تحتِ پایش).
- **[VERIFY]** `tests/test_pm_ins_0021_bridge_build_guard.py` (۴ تست روی HTML ِ واقعیِ قرآن به‌عنوانِ fixture). سنجشِ زنده پس از دیپلوی در همین برگه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + HTML ِ زندهٔ ۹ پروژه

## 2026-11-17 (۴۹) — PM-INS-0021 (ادامه): برنامهٔ قرآن در پیش‌نمایش سفید بود — ماژول‌ها بی‌کوکی ۴۰۱ می‌گرفتند؛ + PM-INS-0020 بندِ ۲ (دستیار)

- **[VERIFY]** سنجشِ زندهٔ (۴۸) روی production (مرورگرِ ناظر، bc21f80d): «WS: متصل» پس از ۵٫۱ و بارِ دوم ۱٫۰ ثانیه؛ زنجیرهٔ کنسول: Bridge اجرا ⇐ WebSocket connected ⇐ registered as bridge ⇐ peer connected؛
  کلیکِ داخلِ پیش‌نمایش در چت: «کلیک کردی روی html (pointerdown)».
- **[FINDING]** خودِ برنامهٔ قرآن در پیش‌نمایش سفید است (متنِ body ۰): `assets/index-CjLBx5Le.js` ⇐ **۴۰۱**. پیش‌نمایش از PM-INS-0015 در sandbox (مبدأِ opaque) است و اسکریپتِ ماژول
  (`type="module" crossorigin`، همهٔ اپ‌های Vite) بی‌کوکی درخواست می‌شود، پس بلیتِ پیش‌نمایش نمی‌رسید.
- **[CHANGE]** `core/auth.preview_allowed`: بلیتِ امضاشده و محدود به همان پروژه در مسیر هم پذیرفته می‌شود (`/proxy/<پروژه>/~pt~<بلیت>/…`)؛ پروکسی بلیت را از مسیر برمی‌دارد، نشانی‌های
  دارایی‌های صفحه را با آن بازنویسی می‌کند (importهای نسبی آن را نگه می‌دارند) و به پاسخِ دارایی‌ها `Access-Control-Allow-Origin: *` می‌دهد (فایل‌های عمومیِ فرانتِ پروژه، بی‌اعتبارنامه).
- **[CHANGE]** PM-INS-0020 بندِ ۲: `assistant._live_counts` — «برگه‌ها» (نظارت و سرکشی) و «تسک‌ها» (اتاق فرمان) با برچسبِ جدا؛ کل و شمارش به همان برچسب‌های صفحه («در انتظارِ ناظر»…)؛
  ۵ برگهٔ آخر با شماره و زمانِ دبی؛ در دستورِ سیستمی: عددِ یکی را برای دیگری نگو، «آخرین برگه» = بزرگ‌ترین شماره.
- **[VERIFY]** +۲ تست (بلیت در مسیر فقط همان پروژه/GET؛ پروکسی)؛ pytest ۸۸۹ سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۵۰) — فوری PM-INS-0020: کلیدها از نتیجهٔ واقعی، ✅ ِ درست، زمانِ محلی، و خلاصهٔ یک‌صفحه‌ایِ اتاق فرمان

- **[OWNER]** (هماهنگ‌کننده، ۰۹:۴۸ دبی) بندِ ۶: (الف) پنجرهٔ نتیجهٔ Gemini Pro پس از ۴۵ ثانیه باز نشد، (ب) «کلید ✓ · آزموده نشده» با وجودِ تستِ موفق، (ج) GPT-4o با ✅ با کلیدِ خراب،
  (د) زمان‌ها UTC؛ بندِ ۱۳: خلاصهٔ یک‌صفحه‌ای + پاک‌سازیِ امنِ تکراری/کهنه با پیش‌نمایش و تأیید، بی حذفِ خودکار.
- **[FINDING]** دادهٔ production درست بود (DeepSeek/Gemini Pro/Flash/Cloud Code ⇐ `last_call.ok=True` ِ امروز)؛ تبِ «کلیدهای AI» فقط هنگامِ باز شدنِ صفحه می‌خواند و پس از تست تازه نمی‌شد؛
  مصرفِ واقعی (عامل، چت) هم ثبت نمی‌شد. فهرستِ «مدل پیش‌فرض برای استخراج فایل» ✅ را از رجیستری می‌داد، نه از تنظیمات و کلید. `tested_at`/`last_call.at` بی‌منطقهٔ زمانی ذخیره می‌شد.
- **[CHANGE]** `ModelsView`: نوارِ «⏳ در حالِ تستِ …» در طولِ تست؛ پنجرهٔ نتیجه همیشه باز می‌شود؛ پاسخِ نرسیده ⇒ پیامِ روشن و تازه‌سازیِ خودکار پس از ۲۰ ثانیه؛ رویدادِ `models:tested`.
  `SettingsView`: با آن رویداد و با بازگشت به تب دوباره می‌خواند. `ai_manager._schedule_usage_log`: هر فراخوانیِ موفقِ واقعی `last_call` (source=real_use، حداکثر ۱ بار در ۱۰ دقیقه برای هر مدل).
  `GET /oversight/models/extraction-default`: `enabled` از تنظیمات + `key_state` (ok/failed/untested/no_key) از تازه‌ترین فراخوانیِ واقعیِ همان provider؛ ✅ فقط روشن + کلیدِ سالم (⚠️/🔑✕/❔ در غیرِ این صورت).
  زمان‌ها: ذخیره با `+00:00`؛ `lib/time.ts` (`localTime`) مقدارِ بی‌منطقه را UTC می‌خواند و به ساعتِ مرورگر (دبی) نشان می‌دهد.
- **[CHANGE]** بندِ ۱۳: `services/oversight_summary.py` + `GET /oversight/summary`، `GET /summary/cleanup-preview`، `POST /summary/cleanup` (فقط با `confirm=true`؛ بایگانی با `owner_cleanup_duplicate`
  + `merged_into` / `owner_cleanup_stale` — هیچ حذفی)؛ `components/OversightSummary.tsx` بالای /oversight: خودکار/خاموش و چرا برای هر پروژه، ۱۰ تسکِ مهم، پیش‌نمایشِ تیک‌دار و تأیید.
- **[VERIFY]** `tests/test_pm_ins_0020_summary.py` (۴)؛ pytest و build در ship؛ سنجشِ زنده در همان برگه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + next build

## 2026-11-17 (۵۱) — سنجشِ زندهٔ PM-INS-0020 و PM-INS-0021 روی production و جواب در برگه‌ها

- **[VERIFY]** PM-INS-0021 (مرورگرِ ناظر، c0d9b16): «WS: متصل» quran ۴٫۶ ث (اجراهای دیگر ۱٫۰ و ۵٫۱)، video-processor ۵٫۶، trading-system ۴٫۶؛ اپِ قرآن در پیش‌نمایش رندر شد (۵۲۱ نویسه، پیش‌تر ۰ و ۴۰۱ روی
  `assets/index-CjLBx5Le.js`)؛ کلیک در چت: «کلیک کردی روی دکمه "تمرین" (pointerdown)»؛ «🔍 تشخیص»: «⚠️ Bridge در بیلدِ production ِ پروژه خاموش است (VITE_ENABLE_INSPECTOR_BRIDGE…)»؛
  `bridge-survey` روی production: ۳ با Bridge، ۵ بی Bridge، Lifemanager بی نشانیِ فرانت. جواب: fixed + تصویر.
- **[VERIFY]** PM-INS-0020 (9a26974): دستیار با همان پرسش ⇐ «PM-INS-0021 … ۱۰:۳۳ دبی؛ در انتظارِ ناظر ۱» (واقعی: بیشینه ۲۱، open=1)؛ تبِ کلیدها: OpenAI ✕، Claude ✕، Gemini ✓، DeepSeek ✓،
  Perplexity آزموده‌نشده (درست)؛ استخراج: GPT-4o off/failed؛ تستِ Gemini Pro: نوارِ «در حالِ تست» و پنجرهٔ نتیجه پس از ۱۰۹ ثانیه؛ `last_call.at` با `+00:00`؛
  خلاصه: ۹ مخزن، ۱٬۳۷۹ باز (۱٬۲۲۱ پیشنهاد، ۱۱۴ در انتظار، ۴۴ منتظرِ بازبینی)، ۶۱۵ بایگانی، ۳٬۰۵۸ گزارش، ۴ مدلِ روشن؛ پاک‌سازی: ۸ تکراری در ۴ گروه، ۸۴۳ کهنه — پیش‌نمایش باز شد، تأیید نزدم.
  جواب: fixed + تصویر.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی + API روی production

## 2026-11-17 (۵۲) — فوری PM-INS-0022: Bridge برای همهٔ پروژه‌ها در پیش‌نمایش

- **[OWNER]** (هماهنگ‌کننده، ۱۳:۵۸ دبی) PM-INS-0020 و 0021 تأیید شد. حالا: Bridge و لاگ در چت برای همهٔ پروژه‌ها — در پاسخِ پروکسیِ پیش‌نمایشِ detective_1، language، allin1، lifemanager، project_management
  هیچ Bridge ای نیست؛ Detective-1 ۴۶ ثانیه «منتظر Bridge». پروکسی Bridge ِ ۲٫۵ را فقط در پاسخِ پیش‌نمایش تزریق کند (بی‌کامیت)؛ «🔍 تشخیص» منبع را بگوید؛ اپ‌های فرانت/بک‌اندِ جدا کامل باز شوند.
- **[CHANGE]** `render_logs._inject_preview_bridge`: صفحه‌ای که Bridge ندارد (`analyze_bridge_html`) قالبِ فعلیِ `INSPECTOR_BRIDGE_SCRIPT` را با نشانیِ هابِ همان پروژه پیش از `</body>` می‌گیرد، با نشانهٔ
  «injected by the preview proxy»؛ صفحه‌ای که خودش Bridge دارد دست نمی‌خورد. `debug-bridge`: `bridge_source` (repo / preview_injection) و پیامِ «ℹ️ Bridge در ریپوی این پروژه نیست — پیش‌نمایش … تزریق می‌کند».
- **[VERIFY]** `tests/test_pm_ins_0022_preview_bridge.py` (۳). سنجشِ زنده در برگه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest

## 2026-11-17 (۵۳) — PM-INS-0022 (ادامه): اپ‌های Next.js در پیش‌نمایش، کلیک روی SVG، fetch ِ صفحه با بلیت

- **[VERIFY]** پس از e48848a: پاسخِ پروکسیِ ۵ پروژه (detective_1، language، allin1، lifemanager، project_management) همه Bridge ِ تزریق‌شده دارند؛ «WS: متصل»: Detective-1 ۶٫۱ ث، language ۶٫۶، ALLIN1 ۵٫۶.
- **[FINDING]** (۱) Detective-1 و ALLIN1 (Next.js) سیاه/خالی: chunk ها و CSS از مسیرِ مطلقِ `/_next/static/…` ⇐ `/_next` ِ خودِ AI Creator (اپِ اشتباه) ⇒ ChunkLoadError و ERR_BLOCKED_BY_ORB.
  (۲) language: کلیک روی آیکنِ SVG ⇐ `TypeError: el.className.split is not a function` در قالبِ Bridge ⇒ کلیک به چت نمی‌رسید. (۳) fetch/XHR ِ مطلقِ خودِ صفحه از پروکسی بی بلیت ⇒ ۴۰۱.
- **[CHANGE]** `render_logs._rewrite_next_paths` (HTML و پاسخ‌های JS/CSS ِ پروکسی: `"/_next/`، `'/_next/`، `\"/_next/`، `url(/_next/` ⇐ مسیرِ پروکسیِ همان پروژه با بلیت)؛ قالبِ Bridge: className ِ غیرِرشته‌ای (SVG)؛
  اسکریپتِ رصدِ پروکسی fetch/XHR ِ مطلق را به مسیرِ بلیت‌دار می‌برد. محدودیتِ آگاهانه: پروکسی فقط GET است (نوشتن روی بک‌اندِ پروژه‌ها از پیش‌نمایش نه)؛ ورودِ گوگلِ خودِ اپ‌ها در پیش‌نمایش ممکن نیست.
- **[VERIFY]** +۳ تست؛ pytest ۸۹۹ سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۵۴) — PM-INS-0022 (ادامه): ناوبریِ سمتِ کاربرِ Next.js داخلِ پیش‌نمایش می‌ماند

- **[VERIFY]** پس از af2170f: Detective-1 و ALLIN1 بالا می‌آیند (متن ۰ ⇐ ۱۰۰ نویسه)؛ language کلیک روی SVG را ثبت کرد («کلیک کردی روی path»)؛ WS: ۶٫۶ / ۵٫۶ / ۵٫۱ ث.
- **[FINDING]** نگهبانِ ورودِ خودِ Detective-1 و ALLIN1 به `/login` می‌رود: درخواستِ RSC ِ Next با شیءِ URL ِ مطلق ساخته می‌شود (رهگیر فقط رشتهٔ «/…» را می‌گرفت) و پروکسی هدرهای RSC را نمی‌فرستاد
  ⇒ بازگشتِ Next به ناوبریِ کامل ⇒ خروج از پیش‌نمایش به `/login` ِ خودِ AI Creator (۴۰۴/۴۰۱).
- **[CHANGE]** اسکریپتِ رصدِ پروکسی: `_px` برای رشته‌های مطلق/نسبی، `URL` و `Request` ِ هم‌مبدأ؛ `history.pushState/replaceState` زیرِ مسیرِ پروکسی؛ پروکسی هدرهای `RSC`، `Next-Router-State-Tree`،
  `Next-Router-Prefetch`، `Next-Url` را می‌فرستد و پاسخِ `text/x-component` هم بازنویسیِ `/_next/` می‌گیرد.
- **[VERIFY]** +۱ تست؛ pytest سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۵۵) — PM-INS-0022 (ادامه): بارِ RSC ِ خروجیِ ایستای Next (text/plain)

- **[VERIFY]** پس از 196f71f: قابِ Detective-1 و ALLIN1 داخلِ مسیرِ پروکسی می‌ماند (پیش‌تر به `/login` ِ AI Creator می‌پرید)؛ Detective-1 بی‌خطا.
- **[FINDING]** ALLIN1 خروجیِ ایستای Next است و بارِ RSC را به‌صورتِ `…/index.txt` با `text/plain` می‌دهد ⇒ ارجاعِ `/_next/static/css/…` در آن بازنویسی نمی‌شد ⇒ یک CSS از `/_next` ِ AI Creator.
- **[CHANGE]** بازنویسیِ `/_next/` برای پاسخ‌های `text/plain` و `json` هم.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۵۶) — PM-INS-0022 (ادامه): حلقهٔ ورودِ Detective-1 در پیش‌نمایش

- **[VERIFY]** پس از d28a0a7 پذیرش برقرار شد: «WS: متصل» Detective-1 ۶٫۲ ث، language ۵٫۱، ALLIN1 ۵٫۵؛ کلیک در چت ۰٫۳ ثانیه پس از کلیک برای هر سه («Sent message … click» از خودِ Bridge)؛
  language صفحهٔ ورودِ خودش («لهجه لبنانی … ورود با گوگل») و ALLIN1 داشبورد/ورودِ خودش («Banking Ops | Dashboard | Customers …») را کامل نشان دادند.
- **[FINDING]** Detective-1 سیاه می‌ماند: روترِ Next مسیر را `/api/render/inspector/proxy/…/login` می‌بیند، هیچ مسیری نمی‌خورد و نگهبانِ ورود دوباره به `login?next=<مسیرِ پروکسی>` می‌برد — حلقه.
- **[CHANGE]** اسکریپتِ رصد برای صفحه‌های Next (`__STRIP__`): پیش از اسکریپت‌های اپ، نشانیِ دیدنی به مسیرِ خودِ اپ برمی‌گردد (`replaceState`)؛ درخواست‌ها همچنان از پروکسی؛ history برای Next پیشوند نمی‌گیرد.
- **[VERIFY]** +۱ تست؛ pytest سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۵۷) — سنجشِ نهاییِ PM-INS-0022 روی production و جواب در برگه

- **[VERIFY]** روی 5ad6d72، مرورگرِ ناظر: «WS: متصل» Detective-1 ۶٫۲ ث، language ۶٫۴، ALLIN1 ۵٫۷؛ کلیک تا ثبت در چت ۰٫۳ ث برای هر سه؛ Detective-1 صفحهٔ ورودِ خودش را پایدار نشان داد
  (حلقه رفع شد)؛ «🔍 تشخیص»: Detective-1 ⇐ `preview_injection`، quran ⇐ `repo`. جواب در برگه: fixed + تصویر.
- **[TODO]** (آگاهانه) ورودِ گوگلِ خودِ اپ‌ها داخلِ sandbox ِ پیش‌نمایش ممکن نیست؛ پروکسی فقط GET.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production

## 2026-11-17 (۵۸) — فوری PM-INS-0023: هویتِ مدل، یک رویداد = یک خط، ضبطِ بی‌پنجرهٔ اشتراک

- **[OWNER]** (هماهنگ‌کننده، ۱۶:۲۴ دبی) برگهٔ ۲۲ و «عامل» تأیید شد. مانده‌ها: (۱) برچسبِ deepseek-chat ولی متن «Claude 3.5 Sonnet از API ِ Anthropic»، ۱۲٬۷۸۸ توکن برای یک خط؛ (۲) در
  پیش‌نمایشِ language هر کلیک دو بار در چت؛ (۳) راهی برای آزمودنِ «ضبط» بی‌پنجرهٔ انتخابِ اشتراکِ صفحه.
- **[CHANGE]** (۱) `services/model_identity.py`: یادداشتِ «هویتِ تو (واقعیت — سرور تعیین کرده)» با نام، شناسه، provider و مسیر (کلیدِ API / اشتراکِ OAuth) + «فقط همین را بگو»؛ در همهٔ
  پرامپت‌های چتِ بازرس (`general_instructions_text`) و برای پرسشِ فقط‌هویتی مسیرِ سبک (بی‌بافتِ مخزن، ۴۰۰ توکن خروجی)؛ اگر مدلِ جایگزین جواب داد، هویتِ همان را سرور می‌گوید.
  (۲) پنجرهٔ حذفِ تکراری از ۲ به ۶۰ ثانیه: رویدادی که هنگامِ وصل‌شدنِ WS هم با postMessage رفت و هم در صفِ سوکت ماند، با تأخیرِ چندثانیه‌ای دوباره ثبت می‌شد (کلید همان مُهرِ زمانیِ میلی‌ثانیه‌ای است).
  (۳) «🖥 ضبطِ سمتِ سرور» در پنجرهٔ ضبط: بی getDisplayMedia و بی میکروفون؛ Chromium ِ سرور صفحهٔ واقعیِ پروژه را عکس‌برداری می‌کند (`start-screencast`) و کلیک/تایپ از Bridge ثبت می‌شود؛
  `start-screencast` نشانیِ پیش‌نمایش/خالی را به فرانتِ واقعیِ پروژه برمی‌گرداند (`resolve_preview_frontend_url`، مشترک با پروکسی).
- **[VERIFY]** `tests/test_pm_ins_0023_identity_recording.py` (۵)؛ pytest ۹۰۶ سبز. سنجشِ زنده در برگه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest

## 2026-11-17 (۵۹) — سنجشِ زندهٔ PM-INS-0023 روی production و جواب در برگه

- **[VERIFY]** (۱) همان پرسشِ هویتی در چتِ بازرسِ quran: deepseek-chat ⇐ «DeepSeek Chat … API دیپ‌سیک با کلید API» (۲۳۸ توکن، پیش‌تر ۱۲٬۷۸۸)؛ gemini-2.5-flash ⇐ «Gemini 2.5 Flash … API ِ Google»
  (۲۴۴)؛ cloud_code ⇐ «claude-sonnet-5-5 … اشتراک Claude (توکن OAuth)، نه کلید API». (۲) کلیک در language پیش از «WS: متصل» ⇐ Bridge ۱ کلیک فرستاد، چت دقیقاً ۱ خط؛ نسخهٔ صف‌شده
  در «duplicate dropped» شمرده شد. (۳) «🖥 ضبطِ سمتِ سرور» روی quran: start ⇐ start-screencast ۲۰۰ ⇐ ۲ کلیک ⇐ پایان ⇐ پیش‌نمایشِ ضبط پس از ۶۵٫۶ ث (۱ keyframe، ۴ تعامل، پرامپتِ درست).
  جواب: fixed + تصویر.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی + API روی production


## 2026-11-17 (۶۰) — فوری PM-INS-0024: عددهای «تسک‌های فعال» ِ خانه = خلاصهٔ اتاق فرمان؛ ریزِ مصرفِ دیسک و پاک‌سازیِ امن

- **[OWNER]** (هماهنگ‌کننده، ۱۸:۲۴ دبی، بند ۹ «خانه همیشه سینک») (۱) کارتِ «تسک‌های فعال» در خانه «در انتظارِ بازبینی 267 · در حالِ اجرا 0» و خلاصهٔ یک‌صفحه‌ایِ اتاق فرمان
  «۱٬۳۷۹ تسکِ باز: پیشنهادِ اسکن ۱٬۲۲۱، در انتظار ۱۱۴، منتظرِ بازبینی ۴۴» — خانه همان تعریف و همان API را بخواند. (۲) دیسک ۷۸٫۶٪ و «آخرین پاک‌سازی 0MB» — چه جا گرفته
  (ده پوشه/جدولِ بزرگ)، پاک‌سازیِ امن با پیش‌نمایش و تأیید، هشدارِ تلگرام بالای ۸۵٪.
- **[FINDING]** (۱) خانه `tasks_by_status` ِ `/api/oversight/status` را می‌خواند که **تسک‌های بایگانی‌شده را هم** می‌شمارد (۲۶۷ منتظرِ بازبینی = ۴۴ باز + ۲۲۳ بایگانی)؛ خلاصه از
  `/api/oversight/summary` (باز = بایگانی‌نشده و نه done/cancelled). (۲) گزارشِ زندهٔ `/api/oversight/disk`: `tasks.json` به‌تنهایی ۱۲۷MB، `reports.json` ۱۷MB، `extractions.json` ۴MB؛
  فایل‌های قابلِ بایگانیِ janitor فقط ~۲MB و همه کمتر از ۷ روز ⇒ «0MB آزاد» درست بود (درایو وصل است). بقیهٔ ۸۰۲MB در گزارش دیده نمی‌شد. ضبط‌های بازرس در `/tmp` اند، نه دیسک.
- **[CHANGE]** فرانت: `lib/liveStats.ts` ⇐ `summary` از `/api/oversight/summary`؛ کارتِ خانه عدد = `totals.tasks_open` و زیرنویس = همان برچسب‌ها و ترتیبِ `open_by_status` ِ خلاصه.
  `components/DiskPanel.tsx` در خلاصهٔ یک‌صفحه‌ای (`/oversight#disk`): درصد، ۱۰ پوشه و ۱۰ فایلِ بزرگ، جدول‌های بزرگِ پایگاه‌داده، پیش‌نمایش ⇐ تیک ⇐ تأیید. کارتِ دیسکِ خانه بزرگ‌ترین فایل
  را می‌گوید و به `/oversight#disk` می‌رود. بک‌اند `services/disk_janitor.py`: `breakdown()` (در `report()`)، `db_tables()` (`dbstat`، وگرنه شمارِ سطر)، `cleanup_preview()` (کش/موقت ⇐ حذف؛
  لاگِ بیش از ۱۴ روز و فایلِ کهنهٔ اسکن/آپلود ⇐ اول درایو بعد حذف؛ پایگاه‌داده و JSONها هرگز)، `cleanup_apply()` (فقط مسیرهای همان پیش‌نمایش، بی درایو چیزی بایگانی‌کردنی برداشته نمی‌شود)،
  `telegram_alert()` (فقط ≥۸۵٪ یا خطای نوشتن، با ۵ فایلِ بزرگ). مسیرها: `GET /api/oversight/disk/cleanup-preview`، `POST /api/oversight/disk/cleanup` (`confirm: true`). زمان‌بندِ ۶ساعته
  حالا تلگرام را از `telegram_alert` می‌فرستد؛ بنرِ خانه همچنان از ۸۰٪.
- **[VERIFY]** `tests/test_disk_janitor.py` +۳ (ریزِ مصرف، پیش‌نمایش/اعمالِ امن، آستانهٔ ۸۵٪)؛ pytest ۹۰۹ سبز؛ `npm run build` سبز؛ `check_frontend_api.py` ۰ ناهم‌خوان.
- **[TODO]** `tasks.json` ِ ۱۲۷MB بزرگ‌ترین مصرف‌کنندهٔ شناخته‌شده است — پیشنهاد: بردنِ تسک‌های بایگانی‌شده (۶۱۵) به درایو با نسخهٔ سبک، مثلِ `reports_archive` (تصمیمِ مالک).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + build + گزارشِ زندهٔ دیسک

## 2026-11-17 (۶۱) — سنجشِ زندهٔ PM-INS-0024 روی production و جواب در برگه

- **[VERIFY]** روی 02f9c21: کارتِ خانه «۱٬۳۷۹ — پیشنهادِ اسکن ۱٬۲۲۱ · در انتظار ۱۱۴ · منتظرِ بازبینی ۴۴» = خلاصهٔ اتاق فرمان. پنلِ دیسک: ۷۸٫۶٪، `database.db` ۴۸۵MB
  (project_files ۱۳۱MB، render_logs ۹۷MB + ایندکس‌ها حدودِ ۷۲MB، ai_logs ۹۶MB، inspector_messages ۴۶MB)، `tasks.json` ۱۲۲MB، `oversight/verify_evidence` ۹۲MB. پیش‌نمایشِ پاک‌سازیِ فایلی خالی است
  (هیچ کش/لاگِ فایلی/فایلِ کهنه‌ای نیست). جواب: partial — هر دو تصویر گرفته شد.
- **[TODO]** تصمیمِ مالک: (الف) render_logs/ai_logs ِ قدیمی ⇐ درایو ⇐ حذفِ ردیف (VACUUM ۴۸۵MB جای موقت می‌خواهد، فقط ۱۹۲MB آزاد است)؛ (ب) تسک‌های بایگانی‌شده از `tasks.json` به درایو.
  نکته: `RenderLogSettings.retention_hours` = ۴۸ ولی ۹۷MB لاگ مانده ⇒ باید بررسی شود که آیا پاک‌سازیِ دوره‌ایِ render_logs اجرا می‌شود.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API و اسکرین‌شات روی production

## 2026-11-17 (۶۰) — PM-INS-0024 «الف»: لاگ‌های قدیمی به درایو و بیرون از پایگاه‌داده؛ نگه‌داریِ ۴۸ ساعته واقعاً اجرا می‌شود

- **[OWNER]** (هماهنگ‌کننده، شبِ ۱۷ نوامبر) فقط «الف»: ردیف‌های render_logs ِ بیش از ۱۴ روز و ai_logs ِ بیش از ۳۰ روز اول به‌صورتِ فایلِ فشرده به درایو (دیدنی/جست‌وجوپذیر از «لاگ رندر › آرشیو»)
  و بعد از جدول حذف؛ «ب» انجام نشود؛ نگه‌داریِ ۴۸ ساعته‌ای که اجرا نمی‌شد درست شود؛ پیش‌نمایش و عددِ قبل/بعد روی production.
- **[FINDING]** `render_service.cleanup_old_logs` (نگه‌داریِ ۴۸ ساعته) هیچ‌جا زمان‌بندی نشده بود (فقط endpoint ِ دستی) و «آرشیو» را دوباره **داخلِ همان پایگاه‌داده** (`render_log_archives`) می‌نوشت.
- **[CHANGE]** `services/log_archive.py` + جدولِ `log_drive_archives`: پیش‌نمایش؛ انتقالِ دسته‌ایِ (۲۰٬۰۰۰) قدیمی‌ترین‌ها به‌صورتِ JSONL ِ gzip به درایو («بایگانیِ سرور/<جدول>»)، حذفِ دقیقاً همان ردیف‌ها فقط پس از
  تأییدِ درایو، فهرست و جست‌وجو (دانلودِ فایل‌های هم‌پوشان، کش)؛ `/api/render/log-archive/{preview,run,status,list,search}` (run فقط با confirm، در پس‌زمینه)؛ پاک‌سازِ ۶ ساعته آن را با
  `retention_hours` (۴۸ ساعت) و ۳۰ روزِ ai_logs اجرا می‌کند؛ `components/LogDriveArchive.tsx` در «لاگ رندر › آرشیو». درایو وصل نباشد ⇒ هیچ حذفی. «ب» دست نخورد.
- **[DECISION]** بخشِ دومِ پیام (commit ِ واقعی با مدلِ ضعیف در project-management): مسیرِ «اعمال» ِ بازرس ویژه همیشه شاخهٔ تازهٔ `inspector/smart-fix-…` + PR می‌سازد و هرگز روی main
  نمی‌نویسد؛ به «فقط پایش» ربطی ندارد — هیچ تنظیمی لازم نیست. خطر فقط در **ادغامِ** آن PR است (= دیپلوی، بی‌تست/بی‌دروازهٔ ship.sh). «اجرای خودکار» برای این مخزن قفل است (`_SELF_REPOS`). چیزی روشن نکردم.
- **[VERIFY]** `tests/test_pm_ins_0024_log_archive.py` (۶). سنجشِ production در همان برگه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest

## 2026-11-17 (۶۱) — PM-INS-0024 «الف»: اجرا روی production + کوتاه‌کردنِ WAL

- **[VERIFY]** پس از a55a6ca، پاک‌سازِ ۶ ساعته در نخستین تیک اجرا شد: render_logs ۳۹۴٬۹۳۲ ⇐ ۴٬۴۹۰ ردیف (۳۹۰٬۴۴۲ در ۲۰ فایلِ درایو)، ai_logs ۲۸٬۴۹۰ ⇐ ۵۸۹ (۲۷٬۹۰۱ در ۲ فایل)؛
  جدول‌ها: render_logs ≈۱٫۳MB و ai_logs ≈۲MB (پیش‌تر ≈۱۷۰ و ۹۶MB).
- **[FINDING]** دیسک ۸۰٫۱٪ ⇐ ۸۵٫۲٪: حذف‌های بزرگ اول در WAL نوشته شد (`database.db-wal` ۷ ⇐ ۷۴MB) و WAL خودبه‌خود کوچک نمی‌شود؛ `database.db` (۵۰۸MB) حالا ~۲۵۰MB صفحهٔ آزاد دارد که دوباره
  استفاده می‌شود. VACUUM ِ کامل ~۲۶۰MB جای موقت می‌خواهد و فقط ~۱۳۰MB آزاد است — انجام نشد.
- **[CHANGE]** `log_archive.run`: پس از جابه‌جایی `PRAGMA wal_checkpoint(TRUNCATE)`؛ `database.py`: `journal_size_limit=32MB`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API و لاگ‌های production

## 2026-11-17 (۶۲) — PM-INS-0024 «الف»: سنجشِ نهایی و جواب در برگه

- **[VERIFY]** پس از 8a86d8b و اجرای دستی (confirm): `wal_checkpoint(TRUNCATE)` ⇐ WAL ۷۴٫۴ ⇐ ۰MB، دیسک ۸۵٫۱٪ ⇐ ۷۷٫۹٪ (۲۰۹MB آزاد)؛ جست‌وجوی «Traceback» در بایگانیِ render_logs ۱٫۷ ث / ۲۰۰ نتیجه،
  «deepseek» در ai_logs نتیجه داد؛ تبِ «لاگ رندر › آرشیو › ☁️ بایگانیِ درایو» بی‌خطای صفحه. جواب در برگه: fixed + تصویر، همراه با پاسخِ «commit با مدلِ ضعیف» (هیچ تنظیمی لازم نیست؛ شاخه + PR؛ خطر فقط در ادغام).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی + API روی production

## 2026-11-17 (۶۳) — PM-INS-0025: موتور خالق — رعایتِ قیدها، خودسنجی (تست + مرورگر) و اصلاح تا سبز، پیش‌نمایشِ زنده و zip

- **[OWNER]** (هماهنگ‌کننده، ۰۰:۰۶؛ مالک: «موتور خالق خیلی بی‌کیفیت است») پروژهٔ «test-calculator-coordinator» با DeepSeek: منطقِ calculator.js درست، ولی در مرورگر کار نمی‌کند
  (اسکریپت‌ها بی type="module" با export، js/app.js اصلاً بار نمی‌شود)، package.json «type: commonjs» + jest ⇒ تست خطا، با «بدونِ بک‌اند» باز main.py/FastAPI/requirements.txt،
  یادداشتِ «بررسیِ repo» در پرامپتِ مرحلهٔ ۱، و هیچ خودسنجی‌ای پیش از «ساخته شد». پذیرش: همان پروژه دوباره با DeepSeek؛ «2+3=» ⇒ 5 در مرورگر و `npm test` سبز.
- **[FINDING]** `simple_creator._generate_structure` نمونهٔ JSON‌اش عیناً `src/main.py` و `requirements.txt` بود (مدلِ ضعیف کپی می‌کرد)؛ `_generate_file` هر فایل را **بی‌خبر از بقیه** می‌نوشت
  (ریشهٔ ناهماهنگیِ HTML/JS)؛ قیدِ کاربر هیچ‌جا اعمال نمی‌شد؛ هیچ اجرایی پس از ساخت نبود؛ ایمیجِ بک‌اند Node نداشت؛ یادداشتِ repo از `EXECUTOR_DISCLAIMER` ِ مشترک می‌آمد.
- **[CHANGE]** `services/creator_selfcheck.py` (تازه): `detect_constraints` (فقط عبارت‌های صریحِ خودِ کاربر — متنِ قالبِ پرامپت را نمی‌خواند)، قواعدِ ساختار و شکلِ ثابتِ اپِ مرورگری،
  `filter_planned_files`، `order_for_generation` + `context_for_file`، `static_problems` + `deterministic_fixes` (type="module"، بارگذاریِ ورودیِ جامانده، package.json)، `run_tests` (اسکریپتِ تستِ
  package.json با Node، بی‌نصب)، `run_browser` (Chromium روی سرورِ محلیِ ۱۲۷.۰.۰.۱: pageerror، 404، سناریوی کلیک/انتظار، عکس)، `plan_browser_steps`، `fix_loop` (تا ۳ دور؛ قالبِ
  `=== FILE: … ===`). «اجرا نشد» ِ زیرساخت (`blocked`) سبز حساب نمی‌شود و به مدل هم داده نمی‌شود.
  `simple_creator`: فیلدهای `constraints`/`selfcheck`، `run_selfcheck`، عکس‌ها در `_selfcheck/<id>` (پروژه فایلِ اضافه نمی‌گیرد). `simple_projects`: قیدها از `description` ِ خامِ کاربر
  + `structured_prompt.constraints`، `selfcheck: true` (پیش‌فرض)، `POST /projects/{id}/selfcheck`، `GET …/selfcheck/screenshot`، `POST …/preview-url`، `GET /preview/{id}/~pt~…/…` (CSP sandbox،
  nosniff، ACAO *)، `GET …/zip`. `core/auth`: `CREATOR_PREVIEW_PREFIX` با بلیتِ `creator:<id>`. `oversight_strong_prompt`: `NEW_PROJECT_NOTE` و `new_project=True`؛
  `creator_idea_to_prompt`: فیلدِ `constraints`، حذفِ فناوری/endpoint ِ سرور با «بدونِ بک‌اند». `Dockerfile`: `nodejs`. فرانت: `components/CreatorSelfcheckPanel.tsx` در `/project/[id]`.
- **[DECISION]** «npm test» بی npm: Debian ‏`npm` صدها بسته می‌کشد؛ اسکریپتِ تستِ package.json فقط وقتی `node …` است اجرا می‌شود (هیچ نصبی روی سرور) — برای همین اپِ مرورگری `node --test` می‌گیرد.
- **[VERIFY]** `tests/test_creator_selfcheck.py` (۹، شاملِ مرورگرِ واقعی: ماشین‌حسابِ خراب ⇒ دورِ ۰ تست ۰/۱ و سناریو ۴/۵ ⇒ دورِ ۱ سبز ۵/۵). کلِ تست‌ها ۹۲۳ قبول. سنجشِ production در ورودیِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + Chromium ِ محلی

## 2026-11-17 (۶۴) — PM-INS-0025: سنجشِ production + سناریوی کامل‌تر و جلوگیری از «سبز با حذفِ تست»

- **[VERIFY]** پس از d7f304fc، همان درخواستِ هماهنگ‌کننده با DeepSeek روی production: مرحلهٔ ۱ ‏۹ ث، پرامپت ۴٬۶۹۹ نویسه (پیش‌تر ۲۱٬۳۱۶)، بی یادداشتِ repo، `constraints` شاملِ «بدونِ بک‌اند»، ۰ endpoint؛
  ساخت ۱۱۶ ث، ۱۱ فایل (هیچ .py/requirements/Dockerfile)، `static-web`. خودسنجی: دورِ ۰ تست ۴۰/۴۲ و سناریو ۱/۵ ⇒ دورِ ۱ سناریو ۵/۵ ⇒ دورِ ۲ **سبز** (تست ۳۲/۳۲، سناریو ۵/۵، ۰ خطای صفحه).
  مستقل: zip ‏(۱۷٬۳۸۸ بایت) ⇒ `node --test` ‏۳۲/۳۲؛ Chromium: کلیکِ 2+3= ⇒ 5، کیبورد 0.1+0.2=0.3، 7/2=3.5، 123⌫=12، بی خطا.
- **[FINDING]** (۱) 10/0 فقط «خطا» نشان می‌دهد با این‌که پیامِ فارسی در calculator.js هست — سناریو فقط کارِ اصلی را می‌سنجید. (۲) دورِ ۲ تست‌ها را هم بازنویسی کرد (۴۲ ⇒ ۳۲):
  «سبز با کم‌کردنِ تست» ممکن بود. (Node فایلِ بی‌تست را هم یک «test» می‌شمارد.)
- **[CHANGE]** سناریوی مرورگر حالا «هر ویژگیِ دیدنیِ خواسته‌شده» با متنِ موردِ انتظارِ کاربر (۵ تا ۴۰ قدم)؛ شمارشِ «مورد»های نام‌دار (`cases`)؛ کم شدنِ موردها نسبت به دورِ ۰ ⇒ ایراد و سبز نیست؛
  پرامپتِ اصلاح «تست را حذف/ضعیف نکن»؛ `POST …/selfcheck` با `replan` (دکمهٔ «اجرا و اصلاح تا سبز» سناریو را از نو می‌نویسد)؛ ساخت با `max_tokens=8000` (دورهای اصلاح فایلِ کامل می‌نویسند).
- **[VERIFY]** ‏`tests/test_creator_selfcheck.py` ‏۱۰ (تستِ تازه: «اصلاح» با خالی‌کردنِ فایلِ تست سبز نمی‌شود).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API + Chromium روی خروجیِ production

## 2026-11-17 (۶۵) — PM-INS-0025: «اجرا و اصلاح» یک پروژهٔ سبز را بدتر کرد ⇒ اول سناریو، بهترین دور می‌ماند، برگرداندن

- **[FINDING]** آزمونِ `POST …/selfcheck` (replan) روی همان ماشین‌حسابِ سبز (proj_7d391e88) با DeepSeek: سناریوی تازهٔ ۳۹ قدمی انتخابگرهای ناموجود داشت (`data-digit`، `.key-num:nth-child(1)`،
  `html[data-theme]` به‌صورتِ متن) و حلقه **برنامه را به‌خاطرِ سناریوی غلط بازنویسی کرد**: ۳ دور، تست‌ها ۳۲ ⇒ ۲۵ مورد، سناریو ۳۶/۳۹، سبز ⇒ ناسبز. برنامه هنوز کار می‌کند (۲۵/۲۵، 2+3=5)
  ولی ضعیف‌تر شد؛ نسخهٔ سبزِ پیشین را من از zip دارم ولی سرور راهی برای بازگرداندن نداشت. **تقصیرِ آزمونِ من است** و در جواب گفته می‌شود.
- **[CHANGE]** `creator_selfcheck`: قدمی که المان/انتخابگرش در صفحه نیست = ایرادِ **سناریو** (`scenario_error`) ⇒ تا ۲ بار فقط سناریو با HTML ِ واقعی اصلاح می‌شود، به مدلِ اصلاحِ برنامه داده
  نمی‌شود و سبز هم حساب نمی‌شود (`blocked`)؛ `el[attr]` attribute را می‌خواند؛ مقایسه فاصله/سطر را نادیده می‌گیرد (عددها دقیق)؛ هر دور امتیاز می‌گیرد و در پایان **بهترین دور** برمی‌گردد
  (`restored_round`) — اصلاح هرگز پروژه را بدتر از اول رها نمی‌کند؛ پرامپتِ اصلاح «id/class/data-* ِ موجود را عوض نکن». `simple_creator`: پیش از هر «اجرا و اصلاح» نسخهٔ پشتیبان
  (۵ تا، در `_selfcheck/<id>/`)، `undo_last_fix`؛ `POST /projects/{id}/selfcheck/undo`؛ دکمهٔ «↩ برگرداندن به پیش از آخرین اصلاح» در پنل.
- **[VERIFY]** `tests/test_creator_selfcheck.py` ‏۱۴ (تازه: انتخابگرِ غلط فقط سناریو را عوض می‌کند و برنامه دست‌نخورده سبز می‌شود؛ اصلاحِ بدتر برگردانده می‌شود؛ مقایسه؛ undo).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API ِ production + pytest

## 2026-11-17 (۶۶) — PM-INS-0025: ساختِ تازه روی production + قاعدهٔ دقیق‌ترِ «حذفِ تست»

- **[VERIFY]** پس از a182ea09، ساختِ تازهٔ همان درخواست با DeepSeek (proj_18cc2a74): ۲۲۹ ث، ۱۲ فایل، بی فایلِ سرور؛ دورِ ۰ تست ۴۷/۶۸ و سناریو ۳۰/۳۵ (۲ قدمِ «انتخابگر در صفحه نیست» ⇒ ایرادِ سناریو)،
  دورِ ۲: سناریوی ۳۵ قدمی **۳۵/۳۵** (2+3=5، «تقسیم بر صفر مجاز نیست»، ⌫، ٪، 9×7=63، تاریخچه، حالتِ تاریک) و تست ۴۷/۴۷؛ دورِ ۳ بدتر (۵۲/۵۵، ۳۴/۳۵) ⇒ **دورِ ۲ برگردانده شد**
  (`restored_round=2`؛ zip ⇒ `node --test` ‏۴۷/۴۷). سبز اعلام نشد چون موردها ۶۸ ⇒ ۴۷.
- **[DECISION]** «کم شدنِ تعداد» قاعدهٔ کندی بود: ۲۱ تا از ۶۸ از اول رد می‌شدند (تستِ غلط). قاعدهٔ تازه: هر تستی که در اجرای اول **قبول** بود باید با همان نام بماند و قبول شود؛ بازنویسی/حذفِ تستِ
  ردشده مجاز است و گزارش می‌شود (`tests_removed_failing`). نوع با «بدونِ بک‌اند» همیشه `static-web` (این بار `node` آمده بود).
- **[VERIFY]** `tests/test_creator_selfcheck.py` ‏۱۵.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API ِ production + node --test روی zip

## 2026-11-17 (۶۷) — PM-INS-0025: ساختِ سوم + فهرستِ دقیقِ تست‌های ردشده برای مدل

- **[VERIFY]** پس از d114d0b4 ساختِ سوم (proj_f29027be، ۱۳ فایل، static-web): DeepSeek ‏۱۱۷ تست نوشت که ۳۳ تا رد می‌شد؛ سناریوی مرورگر ۳۰/۳۲ ⇒ در دورهای ۱–۳ ‏۳۲/۳۲ ولی هر دور تست‌های
  قبول‌شده را از دست داد (۲۳، ۰، ۳۴ قبول) ⇒ حلقه درست دورِ ۰ را نگه داشت؛ سبز نشد. از سه ساختِ تازه، یکی سبز (proj_7d391e88، پیش از آن‌که آزمونِ replan ِ من ضعیفش کند)،
  یکی ۳۵/۳۵ + ۴۷/۴۷ اما «۲۱ تستِ ردشده حذف شد» (proj_18cc2a74)، یکی این.
- **[FINDING]** مدل از نتیجهٔ تست فقط ۲٬۵۰۰ نویسهٔ **آخرِ** خروجیِ TAP را می‌دید — با ۱۱۷ تست یعنی فقط تست‌های قبول‌شده.
- **[CHANGE]** `failing_tests`: از بلوک‌های `not ok` فهرستِ «نام (فایل:خط): انتظار X بود، Y آمد — خطا» (تا ۱۵) ساخته و به‌جای دمِ خروجی به مدل داده می‌شود؛ پرامپتِ اصلاح:
  «اگر تست با خواستهٔ کاربر می‌خواند کد را درست کن؛ اگر خودِ تست غلط است همان تست را با همان نام اصلاح کن؛ تستِ قبول را دست نزن».
- **[VERIFY]** `tests/test_creator_selfcheck.py` ‏۱۶.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API ِ production + pytest

## 2026-11-17 (۶۸) — PM-INS-0026: بازرس ویژه (مکث هنگامِ قطعی، گزارشِ صادق، دکمه‌های سریع، ژورنال، حافظهٔ کهنه، راه‌اندازیِ سرور) + خطِ «آخرین اجرای واقعی»

- **[OWNER]** (هماهنگ‌کننده، ۰۰:۴۵ دبی ۱۸ نوامبر؛ مالک: «همهٔ زیرقسمت‌ها و دکمه‌ها بررسی شود») الف ۱–۵ و ب — متنِ کامل در برگهٔ PM-INS-0026.
- **[FINDING]** (۱) اجرای مرحله‌ای پس از «Failed to fetch» فقط ۲ و ۴ ثانیه صبر می‌کرد (دیپلوی ~۳ دقیقه)، خروجیِ خالی «نتیجه» حساب می‌شد، تیترِ گزارش همیشه «N مرحله کامل شد» بود و
  بلوکِ «AI اقدام نکرد / مدل ضعیف است» برای هر گزارشِ بی‌فایل می‌آمد. (۲) دکمه‌های سریع فقط `setInspectorChatInput`. (۳) بازرس، عامل و اجرای مرحله‌ای در `inspector_messages`
  می‌نویسند و ژورنال فقط `activity_logs` را می‌خواند. (۴) `project_auto_setup` هر وابستگیِ `react` را «React/Next.js» برچسب می‌زد ⇒ حافظهٔ quran (Vite + React) «React و Next.js» و
  ۳ فیلد (App Router، getStaticProps/next.config، axios + NEXT_PUBLIC_API_BASE_URL). (۵) `GlobalAnalysisProgress` در Layout هر ۳ ثانیه `GET /api/projects` (و چون `project.id` می‌خواند
  ولی فهرست `project_id` دارد، هرگز پیشرفتی هم نمی‌دید)؛ شکستِ شبکه در صفحهٔ پروژه = «پروژه پیدا نشد». (ب) `auto_via_projects_page` فقط تسک را به چتِ بازرس می‌فرستد (کدی اعمال نمی‌کند)؛
  «اعمال» ِ بازرس همیشه شاخهٔ تازه + PR؛ Claude runner برای project-management قفل است (`_SELF_REPOS`).
- **[CHANGE]** فرانت `projects/[id]`: شکستِ شبکه ⇒ «⏸ مکث تا برگشتِ سرور» (`waitForBackend` تا ۱۲۰ ث) و بعد همان مرحله؛ پاسخِ خالی ⇒ «⚪ خالی» و تکرار (۳ بار)؛ `stepOutcome` و تیترِ
  «X از N مرحله کامل شد» + «🔌 K مرحله به‌خاطرِ قطعیِ سرور اجرا نشد — تقصیرِ مدل نیست»؛ گزارشِ تحلیلیِ بی‌فایل دیگر «AI اقدام نکرد» نمی‌گیرد؛ یافته‌ها ۵۰۰ نویسه با شمارهٔ واقعیِ مرحله.
  `quickSendInspector`: دکمه‌های سریع می‌فرستند (در حینِ اجرای دیگر، متن در کادر + راهنما). صفحهٔ پروژه: «سرور در حال راه‌اندازی… تلاشِ دوباره» و تلاشِ خودکار پس از `/health`؛
  `ProjectsView`: همان به‌جای «پروژه‌ای نیست». `GlobalAnalysisProgress`: ۳۰ ث (۳ ث فقط وقتی تحلیلی در جریان است)، در تبِ پنهان هیچ، `project_id`.
  بک‌اند: `project_journal.sync_inspector_activity` (پاسخ‌های بازرس ⇒ ژورنال، `act_insp_<id>`، تکرارناپذیر، ۳۰ روزِ گذشته را هم پر می‌کند) در `/journal` و `/journal/stats` و گزارش‌ها؛
  `services/memory_stack_review.py` + `POST /api/projects/{id}/memory/review-stack` و پس از هر سینکِ GitHub ِ دارای فایلِ تازه: فیلدِ فریم‌ورکِ ناموجود ⇒ بایگانی با `stale_stack:<fw>`
  (حذف نه)، یک پاراگرافِ «⚠️ اصلاحِ خودکارِ حافظه» بالای دستورات (متنِ اصلی می‌ماند)؛ `project_auto_setup`: Next.js / React / Vite جدا. `oversight_summary.last_real_runs` + کارتِ
  «⏱ آخرین اجرای واقعیِ یک تسک … ؛ هیچ پروژه‌ای اجرای خودکارِ کد ندارد» + «خودمختاری auto ولی فقط verify» + مسیرِ امن.
- **[DECISION]** «ب»: برای آزمونِ یک‌خطی روی project-management **هیچ تنظیمِ اتاق فرمان لازم نیست و نباید عوض شود** — مسیرِ امن «بازرس ویژه» ِ همان پروژه ⇒ «اعمال» ⇒ شاخه + PR. روشن‌کردنِ
  Claude runner برای این مخزن کاری نمی‌کند (قفل) و `allow_push` یعنی commit ِ مستقیم روی main = دیپلوی بی‌تست. چیزی روشن نکردم.
- **[VERIFY]** `tests/test_pm_ins_0026.py` ‏(۴)؛ کلِ تست‌ها ۹۳۲.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + tsc

## 2026-11-17 (۶۹) — PM-INS-0025/0026: سنجشِ production پس از 1e9a8546 + حکمِ سه‌حالته

- **[VERIFY]** «۰۰۲۶»: `POST …/memory/review-stack` روی quran ⇒ پشته React + Vite، ۳ فیلدِ Next.js بایگانی (`stale_stack:Next.js`)، پاراگرافِ اصلاح بالای دستورات. ژورنال پس از سینک ۱ فعالیت
  (پاسخ‌های بازرس در DB کم‌اند: فرانت فقط پیام‌های سشنِ فعال را ذخیره می‌کند — سشنِ ۱۸۳۰). «بررسی امنیت» با DeepSeek Chat (مرورگرِ واقعی، انتخابِ دستیِ مدل): اسکنِ موردیِ عمیق
  ۲۱:۰۰:۳۲ ⇒ ۲۱:۰۵:۲۰ «✅ ۲۶ پیشنهاد از ۴۴ finding»؛ کلیکِ دوم در حینِ اسکن «منتظر بمانید» گرفت. در ۶۰ ثانیهٔ اولِ اجرا ۲ بار `GET /api/projects` (پیش‌تر ~۷ در ۲۰ ث).
  خلاصهٔ اتاق فرمان: هیچ تسکی `last_run_at` ندارد ⇒ خط «هرگز» می‌گفت؛ حالا به اجرای پروژه برمی‌گردد («آخرین اجرای خودکارِ تسک‌ها: ۲۰۲۶-۰۶-۰۷ …»)؛ هر ۹ مخزن «auto ولی فقط verify».
  مکثِ «⏸ تا برگشتِ سرور» روی production زنده آزموده نشد (به یک دیپلویِ هم‌زمان با اجرای مرحله‌ای نیاز دارد) — فقط tsc/بیلد.
- **[VERIFY]** «۰۰۲۵»: «اجرا و اصلاح» (۵ دور، فهرستِ تست‌های ردشده) روی proj_f29027be: دورِ ۲ = تست ۷۴/۷۴ و سناریو ۳۲/۳۲ ⇒ نگه داشته شد؛ مستقل: zip ⇒ `node --test` ‏۷۴/۷۴، Chromium:
  2+3 ⇒ «۵»، 10/0 ⇒ «تقسیم بر صفر مجاز نیست»، 0.1+0.2 ⇒ «۰٫۳»، 7/2 ⇒ «۳٫۵». سبز اعلام نشد: ۸۴ تستِ قبول‌شدهٔ اول به ۷۴ با نام‌های دیگر رسید.
- **[CHANGE]** حکمِ سه‌حالته `verdict`: green / `works_tests_rewritten` (همهٔ تست‌های فعلی + سناریو قبول، ولی تست‌های قبول‌شده بازنویسی شد — 🟡 «نگاه کنید») / not_green؛ پیامِ ساخت و پنل.
  `last_real_runs`: بازگشت به اجرای پروژه وقتی تسک‌ها مهر ندارند (`source`).
- **[VERIFY]** `tests/test_creator_selfcheck.py` ‏۱۷، `tests/test_pm_ins_0026.py` ‏۵.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API + مرورگرِ واقعی روی production
## 2026-11-17 (۷۰) — PM-INS-0025: آزمونِ پذیرش با ساختِ تازهٔ DeepSeek + مبنای «تستِ قبول نباید برود» از همهٔ دورها

- **[OWNER]** (روتینِ صفِ فوری) برگهٔ ۲۵ هنوز بی‌جواب بود؛ پذیرش: «همین پروژه را دوباره با DeepSeek بساز؛ در مرورگر 2+3= ⇒ 5 و npm test سبز، با عدد و عکس».
- **[VERIFY]** روی production (پس از 1e9a854): همان خواسته، `deepseek-chat`، نام «test-calculator-urgent-run» ⇒ مرحلهٔ ۱ ‏۱۳ ث، پرامپت ۴٬۹۱۴ نویسه، **بی** یادداشتِ repo، ۱۳ قید (شاملِ «بدونِ بک‌اند»)؛
  ساخت ۱۵۴ ث، `proj_aea848f1`، `static-web`، ۱۰ فایل (هیچ .py/requirements/Dockerfile). خودسنجی: دورِ ۰ SyntaxError در calculator.js (‏`</calculator.js>` در فایل) ⇒ تست ۰، سناریو ۳۰/۳۸؛
  دورِ ۱ تست ۵۱/۸۱، سناریو ۳۷/۳۸؛ دورِ ۲ تست ۷۹/۸۱، سناریو ۳۸/۳۸؛ دورِ ۳ **سبز**: تست ۷۰/۷۰، سناریو ۳۸/۳۸، ۰ خطای صفحه.
  مستقل روی zip ‏(۱۷٬۸۲۸ بایت): `npm test` ⇒ ۷۰/۷۰؛ Chromium (۳۹۰×۸۴۴): کلیکِ 2+3= ⇒ **5**، 10÷0 ⇒ «تقسیم بر صفر مجاز نیست»، 7÷2=3.5، 123⌫=12، کیبورد 0.1+0.2=0.3،
  تاریخچه ۴ مورد، حالتِ تاریک، `lang=fa dir=rtl`، ۰ خطا. 200×50%= ⇒ 20000 (رفتارِ ویندوز: ٪ = ۵۰٪ ِ ۲۰۰)، نه ۱۰۰ ِ مالک — گزارش شد.
- **[FINDING]** موردهای تست ۸۱ ⇒ ۷۰ در دورِ ۳ و هیچ هشداری: مبنای «تستِ قبول نباید برود» فقط دورِ ۰ بود و دورِ ۰ اصلاً اجرا نشده بود (SyntaxError) ⇒ نگهبان بی‌اثر.
- **[CHANGE]** `creator_selfcheck.fix_loop`: `base_passing` و `base_cases` پس از هر دور بزرگ می‌شوند (اجتماعِ نام‌های قبول‌شده، بیشینهٔ موردها)؛ همهٔ دورها نگه داشته و بهترین با مبنای نهایی انتخاب می‌شود.
- **[VERIFY]** `tests/test_creator_selfcheck.py::test_a_test_that_passed_in_a_later_round_may_not_be_dropped` (روی کدِ قبلی رد، روی کدِ تازه قبول)؛ کلِ تست‌ها ۹۳۳ قبول؛ `npm run build` سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · API ِ production + node --test + Chromium روی zip

## 2026-11-17 (۷۰) — PM-INS-0027: «این فایل را بساز و یک خط بنویس» مستقیم به action_plan؛ لغوِ اسکن دیده می‌شود

- **[OWNER]** (هماهنگ‌کننده، ۰۱:۴۰ دبی ۱۸ نوامبر؛ مالک: «با مدلِ ضعیف مثلِ Claude Code برنامه‌نویسی کند») در بازرس ویژهٔ project-management با Local AI/DeepSeek: «در docs/COORDINATOR_TEST.md
  (اگر نیست بساز) دقیقاً این یک خط را بنویس… اعمال کن (شاخه + PR، بدونِ ادغام)» ⇒ اسکنِ موردیِ عمیق (explicit_keyword ۹۰٪) ⇒ `scan_aborted` («scope با هیچ فایلی نمی‌خورد» — فایل هنوز نیست)
  که هرگز در چت نیامد؛ ۱۰ دقیقه «پیشنهادها چند دقیقه دیگر…». پذیرش: همین درخواست با DeepSeek و جدا با Gemini Flash ظرفِ ۳ دقیقه یک PR (فقط همان فایل/خط، بدونِ ادغام). تنها تغییرِ مجازِ مالک در ریپو.
- **[FINDING]** (۱) دروازهٔ «عملیاتِ سادهٔ فایل» (`_is_simple_file_op`) روی **پرامپتِ ساختارمندشده** اجرا می‌شد که پر از «بررسی/review» است ⇒ ساده شناخته نمی‌شد؛ روی متنِ خودِ کاربر درست
  `True` است. (۲) پیامِ `scan_aborted` در DB بود ولی با مرتب‌سازی بر اساسِ db_id **بالای** پیام‌های محلیِ «در حال اسکن…» (که بعداً با id ِ بزرگ‌تر ذخیره می‌شوند) می‌نشست.
- **[CHANGE]** smart-chat: پیش از تشخیصِ اسکن، `_is_simple_file_op(original_message)` ⇒ بی‌اسکن، مستقیم به action_plan؛ «بنویس/write» هم فعلِ عملیاتِ فایل شد. فرانت: پایانِ اسکن با
  `result.aborted` ⇒ پیامِ «🚫 اسکنِ موردی لغو شد — دلیل» در **پایینِ** چت و همان درخواست یک بار بی‌اسکن (`enable_selective_scan: false`) دوباره فرستاده می‌شود.
- **[VERIFY]** `tests/test_pm_ins_0027.py` ‏(۲). سنجشِ production در ورودیِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · pytest + tsc

## 2026-11-17 (۷۱) — PM-INS-0027: «اعمال» هیچ فایلی commit نکرد ⇒ ادغامِ مراحل و فایلِ خالی

- **[VERIFY]** پس از 80f5b9fc در مرورگرِ واقعی، بازرس ویژهٔ project-management، DeepSeek Chat: **بی‌اسکنِ عمیق**، action_plan در ۳۳ ث — فقط `docs/COORDINATOR_TEST.md` (create).
- **[FINDING]** «اعمال» ⇒ شاخهٔ `inspector/smart-fix-1794952526` ساخته شد و بعد «❌ هیچ فایلی commit نشد»، بی‌دلیل. درخواست به ۳ مرحله تجزیه شده بود (بررسی / نوشتن / شاخه+PR)؛ مرحلهٔ ۳ همان
  فایل را **بی‌محتوا** دوباره آورد و در ادغامِ فرانت جای نسخهٔ مرحلهٔ ۲ را گرفت؛ سرور فایلِ بی‌محتوا را بی‌صدا رد می‌کرد و شاخهٔ خالی می‌ماند.
- **[CHANGE]** enhance-prompt: عملیاتِ سادهٔ فایل (متنِ خودِ کاربر) مرحله‌بندی نمی‌شود؛ فرانت: در ادغامِ مراحل نسخهٔ بی‌محتوا جای نسخهٔ دارای محتوا را نمی‌گیرد؛ apply-action: فایلِ بی‌محتوا
  با پیامِ صریح، و اگر هیچ چیز commit نشد شاخهٔ `inspector/…` ِ خالی پاک می‌شود (`GitHubPRService.delete_branch` فقط برای `inspector/…`).
- **[TODO]** شاخهٔ خالیِ `inspector/smart-fix-1794952526` (از همین آزمون) روی project-management مانده — پاک‌کردنش با مالک.
- **[VERIFY]** `tests/test_pm_ins_0027.py` ‏(۴).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۷۲) — PM-INS-0027: پاک‌کنِ محتوا هر .md/.txt ِ فارسی را خالی می‌کرد

- **[VERIFY]** پس از 003ed542: DeepSeek بی‌مرحله‌بندی، action_plan در **۱۵ ث**، «✅ اعمال تغییرات» ⇒ حالا پیامِ صریح «⚠️ docs/COORDINATOR_TEST.md: محتوای فایل در action_plan خالی است».
- **[FINDING]** محتوا را مدل داده بود؛ `content_sanitizer.sanitize_file_content` آن را خالی کرد: مرحلهٔ ۲ و ۴ («حذفِ خط‌های فارسی/markdown ِ غیرکد از ابتدا و انتها») برای همهٔ `CODE_EXTENSIONS`
  اجرا می‌شد که **md و txt** را هم دارد ⇒ «آزمونِ … PM-INS-0027» ⇒ `""`، «# Title\n\nسلام» ⇒ «# Title». یعنی هر سندِ فارسی‌ای که بازرس/موتور خالق با هر مدلی می‌نوشت ناقص یا خالی commit
  می‌شد (یا اصلاً نمی‌شد) — ریشهٔ واقعیِ «هیچ فایلی commit نشد».
- **[CHANGE]** `PROSE_EXTENSIONS` (md/markdown/mdx/txt/rst) از مراحلِ ۲ و ۴ معاف؛ کد مثلِ قبل محافظت می‌شود.
- **[VERIFY]** `tests/test_pm_ins_0027.py` ‏(۵)؛ کلِ تست‌ها ۹۴۰.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۷۳) — PM-INS-0027: PR با DeepSeek ساخته شد؛ Gemini Flash به نگهبانِ «فایل خوانده نشد» خورد

- **[VERIFY]** پس از 4c5e8a9d، مرورگرِ واقعی، بازرس ویژهٔ project-management، DeepSeek Chat: ارسال ۲۳:۰۴:۴۴ ⇒ action_plan ‏۲۳:۰۴:۵۳ ⇒ «✅ اعمال تغییرات» ⇒ commit ‏۲۳:۰۴:۵۸ ⇒ **PR ‏۲۳:۰۵:۰۰ (~۱۶ ث)**:
  https://github.com/mahdighandi1989/project-management/pull/930 — شاخهٔ `inspector/smart-fix-1794956696`، فقط `docs/COORDINATOR_TEST.md` با یک خط («آزمونِ برنامه‌نویسی با مدلِ ضعیف —
  PM-INS-0027 — deepseek»)، ادغام‌نشده.
- **[FINDING]** Gemini 2.5 Flash: action_plan در ۸ ث، ولی «🚫 اعمال لغو شد: فایل‌های پروژه خوانده نشده بودند» — نگهبانِ فرانت هر plan ِ «بی‌خواندن» را رد می‌کرد، حتی ساختِ فایلِ تازه. و در
  سرور «create» وجودِ فایل را نمی‌سنجید (یعنی می‌توانست فایلِ موجود را بازنویسی کند).
- **[CHANGE]** فرانت: plan ِ فقط-create بی‌خواندن هم اعمال می‌شود؛ سرور: «create» روی فایلِ موجود رد می‌شود («باید modify باشد») — هیچ بازنویسیِ کورکورانه‌ای.
- **[VERIFY]** `tests/test_pm_ins_0027.py` ‏(۶).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + GitHub

## 2026-11-17 (۷۴) — PM-INS-0027: Gemini Flash برای یک خط ۵۰۰ فایل را خواند

- **[VERIFY]** پس از 5c591056، Gemini 2.5 Flash: حلقهٔ عامل این بار رسیدگی نکرد و مسیرِ قدیمی «دامنه: کل پروژه» را برگزید ⇒ ۵۰۰ فایل در ۱۷ دسته، بیش از ۷ دقیقه، بی action_plan در زمانِ آزمون.
- **[FINDING]** `_detect_request_scope` روی پرامپتِ ساختارمند (پر از «پروژه») اجرا می‌شد؛ DeepSeek در همان درخواست «هدفمند» گرفته بود.
- **[CHANGE]** عملیاتِ سادهٔ فایل (متنِ خودِ کاربر) ⇒ همیشه `TARGETED`.
- **[VERIFY]** `tests/test_pm_ins_0027.py` ‏(۷).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + pytest

## 2026-11-17 (۷۵) — PM-INS-0027: پذیرش — دو PR با مدلِ ضعیف، هر کدام فقط یک فایل/یک خط

- **[VERIFY]** مرورگرِ واقعی، بازرس ویژهٔ project-management، موتور Local AI، انتخابِ دستیِ مدل، همان درخواستِ هماهنگ‌کننده:
  - DeepSeek Chat (پس از 4c5e8a9d): ارسال ۲۳:۰۴:۴۴ ⇒ PR ‏۲۳:۰۵:۰۰ (~۱۶ ث) — https://github.com/mahdighandi1989/project-management/pull/930
  - Gemini 2.5 Flash (پس از c4f238d3): ارسال ۲۳:۳۳:۵۱ ⇒ PR ‏۲۳:۳۴:۳۷ (~۴۶ ث؛ دامنهٔ هدفمند، ۲۵ فایل خوانده شد) — https://github.com/mahdighandi1989/project-management/pull/931
  - diff ِ هر دو: فقط `docs/COORDINATOR_TEST.md` (new file، یک خط)؛ هیچ‌کدام ادغام نشده‌اند. بی‌اسکنِ عمیق، بی‌مرحله‌بندی.
- **[TODO]** مالک: دو PR ِ آزمونی ادغام نشوند (یا بسته شوند)؛ شاخهٔ خالیِ `inspector/smart-fix-1794952526` از نخستین تلاش (پیش از پاک‌کنِ خودکارِ شاخهٔ خالی) هنوز هست.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-17 · مرورگرِ واقعی روی production + GitHub

## 2026-11-18 (۷۶) — PM-INS-0028 (فوری): «مرکز دانش درست کار می‌کند؟» — سینکِ پس‌زمینه با پیشرفت، چیپِ تگ، شمارِ استفادهٔ تجربه‌ها

- **[OWNER]** برگهٔ فوریِ ۲۸ (هماهنگ‌کننده، ۰۲:۳۱ دبی ۱۸ نوامبر): ۱) «🔄 سینک از repo» هیچ پیام/درخواستی نشان نداد و تب گیر کرد ⇒ درخواستِ واقعی + نوارِ پیشرفت +
  نتیجه (N تازه، M به‌روز، کدام پروژه‌ها، آخرین سینک کی)؛ ۲) چیپِ تگِ کارت فیلتر نمی‌کند؛ ۳) نشانی از «به کار رفتنِ» تجربه‌ها نیست ⇒ شمارِ استفاده روی هر تجربه +
  خطِ «📚 تجربه‌های به‌کاررفته: …» در پاسخِ بازرس/موتور خالق؛ ۴) توضیحِ سه دکمهٔ دیگر.
- **[FINDING]** سینک یک POST ِ مسدودکننده بود: برای هر فایل در هر مخزن یک GET ِ GitHub (~۳۸۳ فایل، ۹ مخزن) ⇒ دقیقه‌ها، بیش از سقفِ پراکسی؛ دکمه با همان `loading` ِ
  فهرست غیرفعال می‌شد و پایانش `alert()` بود که مرورگرِ خودکار را قفل می‌کند. شمارِ «به‌روز» هم هرگز بالا نمی‌رفت (hash پیش از مقایسه بازنویسی می‌شد).
  هیچ مسیرِ مدلی تجربه‌ها را نمی‌خواند.
- **[CHANGE]** `knowledge_center_service`: `start_sync_job` / `sync_status` (کارِ پس‌زمینه + وضعیتِ زنده)، رد شدنِ فایلِ هم‌sha، شمارِ درستِ added/updated/unchanged،
  `index.last_sync` با جدولِ هر پروژه؛ `find_relevant_entries` + `experience_context` + `record_usage` (`knowledge_center_usage.json`، gitignore) و افزودنِ
  usage به `list_entries`/`get_entry`. مسیرها: `POST /sync` (پیش‌فرض پس‌زمینه، `?wait=true` قدیمی)، `GET /sync/status`، `GET /relevant`.
  بازرس ویژه (`/render/inspector/smart-chat`) و «دستیار» تجربه‌های مرتبط را در پرامپت می‌گذارند و پاسخ با «📚 تجربه‌های به‌کاررفته» تمام می‌شود.
  فرانت: پنلِ سینک با نوارِ پیشرفت و جدولِ پروژه‌ها، چیپ‌های تگ دکمه‌اند، «🧩 استفاده‌شده N بار — آخرین بار … در …» روی کارت و ۱۰ استفادهٔ آخر در جزئیات؛
  `alert` ِ بوت‌استرپ/پردازش ⇒ پیامِ درون‌صفحه‌ای.
- **[VERIFY]** `tests/test_knowledge_center_usage.py` (۷) — پرسشِ «Playwright پشتِ پراکسی» تجربهٔ «Headless Chromium behind a TLS-inspecting egress proxy» را برمی‌گزیند،
  شمار بالا می‌رود، سینکِ دوم هیچ فایلی دانلود نمی‌کند؛ کل: ۹۴۹ سبز، بیلدِ فرانت سبز. مرورگرِ محلی (Playwright، دادهٔ نمونه): کلیک روی چیپِ `proxy` ⇒
  `GET …entries?tag=proxy`، «سینک» ⇒ `POST /sync` + `GET /sync/status` و پنلِ نتیجه؛ بی‌خطای صفحه.
- **[TODO]** موتور خالق و اسکنِ اتاق فرمان هنوز تجربه‌ها را نمی‌خوانند (بندِ ۳ نیمه‌کاره)؛ پذیرشِ «پرسش در بازرس ⇒ نامِ تجربه + بالا رفتنِ شمار» پس از دیپلوی روی production سنجیده نشده.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · pytest + build + Playwright ِ محلی

## 2026-11-18 (۱) — PM-INS-0029: پرسش ⇒ پاسخِ مستقیم (هرگز اسکنِ عمیق)؛ تجربه‌ها در موتور خالق و اسکنِ اتاق فرمان

- **[OWNER]** (هماهنگ‌کننده، ۰۶:۴۹ دبی ۱۸ نوامبر) ۰۰۲۷ تأیید شد — PR های #930 و #931 ادغام نشوند (مالک می‌بندد). PM-INS-0029: در بازرس ویژهٔ Detective-1 (Local AI) پرسشِ «Playwright … پشتِ پراکسی
  ERR_CERT_AUTHORITY_INVALID؛ کوتاه بگو چه کنم؟ (فقط پاسخ، تغییر فایل نه)» به اسکنِ عمیق رفت (semantic_only_vague، ۰ مسیر) و ~۴ دقیقه هیچ پاسخ/لغوی نیامد. پذیرش: پاسخِ متنیِ ≤۶۰ ث با
  «📚 تجربه‌های به‌کاررفته: «Headless Chromium behind a TLS-inspecting egress proxy…»» و بالا رفتنِ «🧩 استفاده‌شده»؛ موتور خالق و اسکنِ اتاق فرمان هم تجربه‌ها را بخوانند.
- **[FINDING]** `is_simple_info_question` هر پرسشی را که واژهٔ «کار نمی/خطا» دارد رد می‌کند ⇒ پرامپتِ ساختارمند ماند، intent resolver «semantic_only_vague» داد و اسکنِ ۰ مسیری شروع شد. تطبیقِ
  تجربه روی متنِ خام درست کار می‌کند (`/api/knowledge-center/relevant` همان تجربهٔ Detective-1 را برمی‌گرداند).
- **[CHANGE]** `inspector_quick_classify.is_answer_only` («فقط پاسخ / تغییر فایل نه / بدون تغییر …» یا پرسشِ «چه کنم/چطور …؟» بی‌درخواستِ تغییر): متنِ خام به‌جای پرامپتِ ساختارمند، **بی‌اسکن**،
  طبقهٔ QUESTION (بی action_plan)؛ اسکنِ بی‌مسیر و بی‌بخش برای پرسش لغو ⇒ پاسخِ مستقیم؛ دلیل به‌عنوانِ نخستین خطِ پیشرفت در چت («💬 پرسش است … پاسخِ مستقیم»). تجربه‌ها: موتور خالق (پرامپتِ
  مرحلهٔ ۱ + `experiences_used`) و `scan_project` ِ اتاق فرمان (خلاصهٔ تجربه‌ها در پرامپتِ اسکن؛ مصرف ثبت می‌شود: `creator`، `oversight_scan`).
- **[VERIFY]** `tests/test_pm_ins_0029.py` ‏(۴)؛ کلِ تست‌ها ۹۵۳. سنجشِ production در ورودیِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · pytest

## 2026-11-18 (۲) — PM-INS-0029: پرسشِ «فقط پاسخ» ۵۰۰ فایل می‌خواند

- **[VERIFY]** پس از 7e2f751c، مرورگرِ واقعی، بازرس ویژهٔ Detective-1، DeepSeek Chat: «💬 پرسش است (فقط پاسخ) — بی‌اسکنِ عمیق، پاسخِ مستقیم»، «نوع درخواست: سؤال»، «📚 تجربه‌های به‌کاررفته:
  «Headless Chromium behind a TLS-inspecting egress proxy — pin the proxy CA by SPKI» (Detective-1) …»؛ usage_count آن تجربه ۰ ⇒ ۱ (inspector، Detective-1).
- **[FINDING]** مسیرِ QUESTION سپس «🔄 پردازش دسته‌ای سؤال: ۵۰۰ فایل در ۴۶ دسته» را شروع کرد (`_detect_request_scope` روی پرسشِ خام FULL_PROJECT داد) ⇒ چند دقیقه، خلافِ «≤۶۰ ث».
- **[CHANGE]** پرسشِ «فقط پاسخ» ⇒ دامنهٔ هدفمند و حداکثر ۶ فایل.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · مرورگرِ واقعی روی production

## 2026-11-18 (۳) — PM-INS-0029: پذیرش روی production

- **[VERIFY]** پس از 0e30c463، مرورگرِ واقعی، بازرس ویژهٔ Detective-1، DeepSeek Chat، همان پرسش: «💬 پرسش است (فقط پاسخ) — بی‌اسکنِ عمیق»، «نوع درخواست: سؤال»، **پاسخِ کامل در ۱۶ ث**
  («پراکسی را صریح بده و فقط CA ِ همان پراکسی را با هش SPKI معتبر کن — نه ignore_https_errors») که با «📚 تجربه‌های به‌کاررفته: «Headless Chromium behind a TLS-inspecting egress proxy — pin the
  proxy CA by SPKI» (Detective-1)، …» تمام شد؛ usage_count ِ همان تجربه ۱ ⇒ ۲ (inspector، Detective-1، ۰۳:۰۰:۳۰ UTC).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · مرورگرِ واقعی روی production

## 2026-11-18 (۴) — PM-INS-0030: «📸 عکس» از صفحهٔ ورودِ خودِ AI Creator؛ پنجرهٔ کنسول با ۰ لاگ باز نمی‌شد

- **[OWNER]** (هماهنگ‌کننده، ۰۷:۴۵ دبی) ۰۰۲۸ و ۰۰۲۹ تأیید شد (پرسشِ Playwright ⇒ ۵۶ ث، بی‌اسکن، با 📚). PM-INS-0030: «📸 عکس» ِ بازرس در Detective-1 عکسِ
  `ai-creator-frontend…/login?next=/api/render/inspector/proxy/gh_mahdighandi1989_detective_1` گرفت؛ پذیرش: روی Detective-1، quran و language عکسِ صفحهٔ اولِ خودِ سایت؛ و بگو 📥/📋/«📋 کنسول» چه
  نشان می‌دهند و 🩹 خوداصلاح را با خطای واقعی بیازما.
- **[FINDING]** `/inspector/screenshot` هر نشانیِ فرستاده‌شده را بی‌بررسی به Playwright ِ سرور می‌داد؛ از وقتی iframe sandbox است (PM-INS-0015) فرانت نشانی/DOM ِ iframe را نمی‌تواند بخواند و نشانیِ
  پروکسی (روی دامنهٔ AI Creator) فرستاده شد ⇒ Playwright ِ بی‌ورود ⇒ «/login». پنجرهٔ «📋 کنسول» فقط وقتی لاگ > ۰ بود رندر می‌شد ⇒ با ۰ لاگ کلیک بی‌اثر بود.
- **[CHANGE]** `_screenshot_target`: نشانیِ پروکسی (`/api/render/inspector/proxy/<id>/…`، با یا بی `~pt~`)، نشانیِ نسبی یا هر نشانی روی میزبانِ خودِ AI Creator ⇒ سایتِ واقعیِ پروژه
  (`resolve_preview_frontend_url`) با همان مسیر، DOM ِ پروکسی کنار گذاشته می‌شود؛ `_looks_like_login` ⇒ `login_warning`؛ پاسخ `target_url`/`target_note`. فرانت: یادداشت/هشدار + عنوانِ صفحهٔ عکس در
  چت، نشانیِ واقعی در کارت. «📋 کنسول» با ۰ لاگ هم باز می‌شود و توضیح می‌دهد لاگ‌ها از کجا می‌آیند.
- **[VERIFY]** `tests/test_pm_ins_0030.py` ‏(۲). سنجشِ production در ورودیِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · pytest + tsc

## 2026-11-18 (۵) — PM-INS-0030: ریشهٔ واقعی — راهنمای ورودِ پروژه از پروکسی بیرون می‌زد

- **[VERIFY]** پس از 54268be8: API ِ `/inspector/screenshot` با نشانیِ پروکسی ⇒ Detective-1 «Detective-1 — دانشنامه اطلاعاتی و شناسایی نفوذ» (صفحهٔ ورودِ خودِ Detective-1)، quran «مرکز دادهٔ قرآن —
  نسخهٔ وب» (روی صفحه «مرکز حفظ قرآن»)، language «آموزش لهجه لبنانی». مرورگرِ واقعی، Detective-1: WS در ۵٫۳ ث؛ «📸 عکس» ⇒ یادداشتِ نشانیِ واقعی + عنوان در ۷ ث؛ «📋 کنسول» با ۰ لاگ باز شد
  (توضیح)؛ «📋 سشن‌های آرشیو» فهرست را نشان داد (auto-verify ها، «🔍 Scan … Phase 5»)؛ 🩹 خوداصلاح با خطای JS ِ واقعی (`Cannot read properties of undefined (reading 'apiBase')`) ⇒ پیشنهادِ اصلاح
  با علت، فایل و diff در ۳۲ ث.
- **[FINDING]** خودِ iframe ِ پیش‌نمایش روی `ai-creator-frontend…/login?next=/api/render/inspector/proxy/gh_…_detective_1` بود: راهنمای ورودِ Detective-1 با `location.href = "/login?next=" +
  pathname` (نسبی) از پیشوندِ پروکسی بیرون می‌زد و AI Creator (که صفحهٔ /login ندارد) دیوارِ ورودِ خودش را نشان می‌داد. `history`/`fetch` در پروکسی بازنویسی می‌شوند ولی `location.href` قابلِ وصله
  نیست. (خطای آزمونیِ 🩹 هم در همین صفحه اجرا شد، نه در Detective-1.) هشدارِ «این عکس صفحهٔ پروژه نیست» برای صفحهٔ ورودِ **خودِ** پروژه نادرست بود.
- **[CHANGE]** `frontend/src/middleware.ts`: ناوبریِ iframe (`sec-fetch-dest: iframe`) به مسیرِ غیر-API که `next/redirect/returnTo/callbackUrl` اش به پروکسی اشاره می‌کند ⇒ ۳۰۷ به همان پروکسی
  (`/api/render/inspector/proxy/<id>[/~pt~…]/login?next=/…`). هشدارِ عکس: صفحهٔ ورودِ میزبانِ خودِ پروژه ⇒ «ℹ️ صفحهٔ ورودِ خودِ سایتِ پروژه است»، میزبانِ دیگر ⇒ «⚠️ … نشانی اشتباه است».

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · مرورگرِ واقعی روی production

## 2026-11-18 (۶) — PM-INS-0030: اصلاحِ تشخیص و پذیرش

- **[FINDING]** (تصحیحِ ورودیِ ۵) بررسیِ درخواست‌های iframe: آخرین تغییرِ نشانی به `ai-creator-frontend…/login?next=…` **هیچ درخواستی ندارد** — `router.replace` ِ Next ِ Detective-1 است و
  نشانیِ دیدنی طبقِ طراحیِ `__STRIP__` (PM-INS-0022) بی‌پیشوندِ پروکسی است. سندِ iframe خودِ Detective-1 است (عنوان «Detective-1 — دانشنامه…»، متن: صفحهٔ ورودِ Detective-1). پس پیش‌نمایش
  درست بود؛ «📸 عکس» همین **نشانیِ دیدنی** را به سرور می‌داد و سرور `/login` ِ واقعیِ AI Creator را عکس می‌گرفت — همان که `_screenshot_target` درست کرد. middleware ِ 37087324 برای این مورد
  لازم نبود؛ برای ناوبریِ واقعیِ `location.href` (درخواست با `sec-fetch-dest: iframe`) درست کار می‌کند (۳۰۷ به همان پروکسی) و بی‌ضرر نگه داشته شد. آزمونِ 🩹 هم در سندِ Detective-1 بود
  (پیشنهاد `backend/detective/main.py` ِ Detective-1 را نشان داد).
- **[VERIFY]** همان نشانیِ کارتِ هماهنگ‌کننده ⇒ `https://detective-1-frontend.onrender.com/` با «ℹ️ این صفحهٔ ورودِ خودِ سایتِ پروژه است …»، عنوان «Detective-1 — دانشنامه اطلاعاتی و شناسایی نفوذ».

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-18 · مرورگرِ واقعی + API روی production

## 2026-11-22 (۱) — PM-INS-0031: «🔐 ورودِ یک‌باره» در بازرس ویژه، راهنمای «از این‌جا شروع کن»، اسکرینِ بزرگ در صفحهٔ باریک

- **[OWNER]** (هماهنگ‌کننده، ۲۱:۱۰ دبی ۲۲ نوامبر، فوری) «در اسکرینِ بازرس واردِ خیلی چیزها نمی‌توانم بشوم چون می‌گوید باید لاگین کنی … پر از آشفتگی است و توضیحی ندارد».
  خواسته: ۱) ورودِ واقعیِ یک‌باره که بازرس/عامل/📸/کلاد با همان نشست کار کنند (رمز در کد/لاگ نماند)؛ ۲) مسیرِ «از این‌جا شروع کن» + یک جملهٔ «چه می‌کند/کی بزنم» کنارِ
  هر دکمه؛ ۳) پیش‌نمایشِ بزرگ در صفحهٔ باریک؛ ۴) جدولِ پذیرش روی هر ۴ پروژه.
- **[FINDING]** iframe ِ پیش‌نمایش عمداً sandbox ِ بی‌`allow-same-origin` است (PM-INS-0015 — نباید به توکنِ AI Creator برسد) ⇒ origin ِ مبهم، بی‌کوکی/localStorage/IndexedDB، و گوگل
  دامنهٔ پروکسی را نمی‌پذیرد؛ برداشتنِ sandbox امنیت را می‌شکند. Bridge هم نیازمندِ commit در ریپوی هر پروژه است و نشست را به سرور نمی‌دهد.
- **[DECISION]** ورود روی **مرورگرِ زندهٔ سرور** روی سایتِ واقعیِ پروژه (نه iframe، نه Bridge): مالک فریم‌ها را می‌بیند و کلیک/تایپ می‌فرستد؛ نشستِ واردشده همان جایی است که
  📸 و عامل اجرا می‌شوند، پس مستقیم قابلِ استفاده است. رمز فقط به صفحهٔ دوردست تایپ می‌شود و جایی ثبت نمی‌شود.
- **[CHANGE]** `services/manual_login.py`: جلسهٔ زندهٔ Playwright (حداکثر ۲، بسته‌شدن پس از ۱۰ دقیقه بی‌کاری، دنبال‌کردنِ تازه‌ترین زبانه = پاپ‌آپِ گوگل)؛ «ذخیره» ⇒
  `storage_state(indexed_db=True)` (Firebase نشستش را در IndexedDB نگه می‌دارد؛ نسخهٔ قدیمی‌تر ⇒ بی‌آن) با AES-GCM (کلید = sha256 ِ signing key ِ پایدارِ سرور) در
  `DATABASE_DIR/manual_login/` برای هر میزبان، ۱۴ روز. API: `/api/inspector-agent/login/{status,start,<id>/frame,<id>/act,<id>/save,<id>/cancel,forget}` (پشتِ دیوارِ ورود).
  مصرف: `browser_agent.login_state_for` (اول ورودِ مالک، بعد Auth Recipe)، `/inspector/screenshot` (`BrowserSession.storage_state`، پاسخِ `signed_in`، هشدارِ صفحهٔ ورود حالا
  می‌گوید «🔐 ورودِ یک‌باره» را بزنید)، `/inspector-agent/snapshot`. فرانت: `InspectorLoginPanel.tsx` (دکمه + پنجرهٔ تمام‌صفحهٔ زنده با تایپ/کلیدها/اسکرول/ذخیره/فراموشی) زیرِ
  دکمهٔ پاور؛ `InspectorGuide.tsx` («🧭 از این‌جا شروع کن»: روشن ⇒ ورود ⇒ بپرس، و یک جمله برای 🔐 📸 🖱 🎬 📋 ⛶ ↗ 🩹 رصد Bridge 🩺 📥 📋 ⚙️؛ پیش‌فرض باز)؛ جملهٔ گام زیرِ پاور؛
  اسکرین `minHeight: min(70vh, 520px)` و دکمهٔ «⛶ بزرگ».
- **[VERIFY]** `tests/test_pm_ins_0031.py` (۴: رمزنگاری روی دیسک، انقضا/فراموشی، اولویتِ ورودِ مالک در عامل، رد نشانیِ بد/جلسهٔ ناموجود)؛ بیلدِ فرانت سبز. آزمونِ زندهٔ محلی (Chromium ِ
  واقعی، `detective-1-frontend.onrender.com`): صفحهٔ ورودِ Detective-1 با دکمهٔ «ورود به سیستم با Google» **سالم** بار شد (برخلافِ iframe)، کلیک روی آن ⇒ پاپ‌آپِ
  `accounts.google.com/v3/signin/identifier` «ادامه در detective-1-frontend.onrender.com» با ۲ زبانه دنبال شد؛ «ذخیره» ⇒ فایلِ رمزنگاری‌شده و `state_for_url` آن را برگرداند.
- **[TODO]** ورودِ واقعی با حسابِ مالک روی هر ۴ پروژه و جدولِ پذیرش (عکسِ صفحهٔ داخلی، کلیکِ عامل، باگِ واقعی از داخل) فقط با حسابِ خودِ مالک ممکن است — سنجیده نشده.
  خطرِ شناخته: گوگل ممکن است ورود در مرورگرِ headless را «این مرورگر امن نیست» رد کند؛ در آن صورت گامِ بعد: ورود با ایمیل/رمزِ خودِ سایت یا واردکردنِ نشست از مرورگرِ مالک.
  برای ماندگاریِ نشست پس از ری‌استارت، signing key باید پایدار باشد (`SECRET_KEY` یا فایلِ کنارِ پایگاه‌داده — هر دو هست).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-22 · pytest + next build + Chromium ِ واقعیِ محلی روی سایتِ Detective-1

## 2026-11-22 (۲) — فوری PM-INS-0032: «دیسک دوباره دارد پر می‌شود» — اندازه‌گیری، ریشهٔ رشد، نشانگرِ دائمی

- **[OWNER]** (هماهنگ‌کننده، ۲۱:۳۳ دبی ۲۲ نوامبر، پیگیریِ برگهٔ ۲۴ «الف») (۱) درصد/حجمِ دیسک و سهمِ هر بخش، و چه چیزی از ۱۸ نوامبر رشد کرده؛ (۲) ریشهٔ رشد را با روشِ ۲۴
  (بایگانی به درایو + جست‌وجو در اپ، هیچ دادهٔ واقعی بی‌بایگانی پاک نشود) ببند و VACUUM ِ امن را بسنج؛ (۳) نشانگرِ دائمی در «فضای ذخیره‌سازی» و اتاق فرمان + هشدارِ بالای ۸۰٪ + یک GET.
- **[FINDING]** زنده (`/api/oversight/disk`، ۲۲-۱۱ ~۲۱:۰۰ UTC): ۸۰٫۳٪، ۱۸۴MB آزاد از ۹۷۳MB. `database.db` ۵۰۸MB ولی جدول‌ها روی‌هم ~۲۳۰MB (project_files ۱۳۸، inspector_messages ۴۹،
  projects ۱۳) ⇒ ~۲۸۰MB صفحهٔ خالی از حذفِ لاگ‌های برگهٔ ۲۴ که فقط VACUUM به دیسک برمی‌گرداند. `tasks.json` ۱۳۶MB، `verify_evidence` ۹۸MB، `reports.json` ۱۸MB، WAL ۸٫۷MB.
  رشد از ۱۷/۱۸ نوامبر (عددهای WORKLOG ۱۷-۱۱ (۶۱)/(۶۲)): آزاد ۲۰۹ ⇐ ۱۸۴MB (−۲۵MB): tasks.json ۱۲۲ ⇐ ۱۳۶ (+۱۴)، verify_evidence ۹۲ ⇐ ۹۸ (+۶)، WAL ۰ ⇐ ۸٫۷ (+۹)، reports.json ۱۷ ⇐ ۱۸ (+۱)؛
  رشدِ جدول‌ها (project_files +۷، inspector_messages +۳) داخلِ صفحه‌های خالیِ پایگاه‌داده رفت و دیسک را پر نکرد. نکتهٔ پنهان: `tasks.json` هر بار با نسخهٔ موقتِ کامل (`.tmp`) بازنویسی
  می‌شود ⇒ وقتی آزاد < ~۱۳۶MB شود، نوشتنِ تسک‌ها شکست می‌خورد. `verify_evidence` هیچ‌وقت از دیسک بیرون نمی‌رفت (فقط «۵ اجرای آخرِ هر تسک»). درصد/ریز در API بود
  (`/api/oversight/disk`) ولی هماهنگ‌کننده آن را نمی‌شناخت و هیچ نشانگرِ همیشه‌پیدایی نبود.
- **[CHANGE]** `services/disk_janitor.py`: `db_space` (page/freelist، WAL، journal_mode)، `consumers` (گروه‌های خودِ مالک + «سایر»)، `record_snapshot`/`growth` (هر ≥۶ ساعت یک عکس در
  `storage/disk_history.json`، حداکثر ۱۲۰)، `status` (فشرده: ٪، آزاد، سطحِ ok/warn≥۸۰/critical≥۸۵، ۶ بزرگ‌ترین، قابلِ بازگشت، رشد، طرحِ VACUUM)، `vacuum_plan` (فضای لازم = دادهٔ زنده×۱٫۱ در WAL
  + tasks.json + ۶۴MB، و اگر /tmp روی همان دیسک است + دادهٔ زنده)، `vacuum_start`/`_vacuum_worker` (`VACUUM INTO /tmp` ⇐ gzip ⇐ درایو «بایگانیِ سرور/database_backups» با تأیید ⇐ دوباره
  نگهبان ⇐ `VACUUM` + `wal_checkpoint(TRUNCATE)`؛ شکست = SQLite برمی‌گرداند)، `drive_archives` (جست‌وجوی نام/متن در «بایگانیِ سرور/<نوع>»). هدفِ تازهٔ پاک‌کن: `oversight/verify_evidence`
  (هر پوشهٔ تسک ِ ۷روز دست‌نخورده ⇐ tar.gz در درایو ⇐ حذف؛ درایو وصل نباشد هیچ). مسیرها: `GET /api/oversight/disk/status`، `GET|POST /api/oversight/disk/vacuum` (POST فقط با confirm)،
  `GET /api/oversight/disk/archives?q=&kind=`؛ `/disk` حالا `vacuum_plan` هم دارد. فرانت: `components/DiskGauge.tsx` (هر ۵ دقیقه تازه) در `inspection/Panels.tsx › StoragePanel` و بالای
  `DiskPanel`؛ `DiskPanel`: جدولِ «سهمِ هر بخش» با ستونِ رشد، کارتِ VACUUM (دکمه فقط وقتی نگهبان اجازه دهد)، جست‌وجوی بایگانی‌های درایو. هیچ قابلیتی حذف نشد.
- **[DECISION]** VACUUM خودکار اجرا نمی‌شود — فقط با دکمه/confirm و نگهبانِ فضا؛ با ۱۸۴MB آزاد الان ممکن نیست (حدودِ ۴۵۰MB لازم). «ب» ِ برگهٔ ۲۴ (تسک‌های بایگانی‌شدهٔ tasks.json به درایو)
  که مالک آن زمان رد کرد، دست نخورد؛ چون tasks.json بزرگ‌ترین رشد است، به تصمیمِ مالک سپرده شد.
- **[VERIFY]** `tests/test_pm_ins_0032_disk_gauge.py` (۸) + `test_disk_janitor.py`؛ کلِ بک‌اند ۹۶۸ سبز؛ `next build` سبز؛ `check_frontend_api` ۰ ناهم‌خوان. سنجشِ production در بخشِ بعد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-22 · API ِ production + pytest + next build

## 2026-11-22 (۳) — PM-INS-0032: سنجشِ production پس از 65e351f + قفلِ پاک‌کن و هشدارِ نادرستِ «درایو وصل نیست»

- **[VERIFY]** `GET /api/oversight/disk/status` زنده: ۸۰٫۲٪، آزاد ۱۷۷MiB، level=warn، بزرگ‌ترین‌ها: database.db ۵۰۸MB (خالیِ داخلش ۲۸۳٫۵MB)، tasks.json ۱۳۶MB، verify_evidence ۹۷MB،
  reports.json ۱۸MB، اسکن/ساختار ۱۳MB، WAL ۸٫۸MB. طرحِ VACUUM: بعد از آن پایگاه‌داده ۲۲۵MB می‌شد، ولی ۴۲۹MB آزاد لازم است ⇒ `possible=false` (درست؛ اجرا نشد).
- **[FINDING]** (۱) هشدار پس از هر ری‌استارت «گوگل درایو وصل نیست» می‌گفت، فقط چون هنوز هیچ دورِ پاک‌کن اجرا نشده بود (`last_run=None`) — درایو وصل است. (۲) پاک‌کنِ زمان‌بندی‌شدهٔ
  آغازِ سرور و اجرای دستیِ من هم‌زمان روی verify_evidence راه افتادند؛ دومی به پوشه‌هایی رسید که اولی تازه به درایو برده بود ⇒ صدها خطای «No such file». هیچ داده‌ای گم نشد (اول درایو، بعد حذف).
  بایگانیِ verify_evidence در جریان است (۹۷ ⇐ ۹۴MB در چند دقیقهٔ اول؛ پوشه‌به‌پوشه به درایو).
- **[CHANGE]** `disk_janitor.run`: قفلِ غیرمسدودکننده — دورِ دوم در حینِ اجرای اولی `busy` برمی‌گرداند و `_last` را دست نمی‌زند؛ `_size` داخلِ try. `needs_alert`: «درایو وصل نیست» فقط وقتی
  یک دورِ واقعی `drive=False` دیده باشد. دو تست.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-22 · API ِ production + pytest

## 2026-11-22 (۴) — PM-INS-0032: ۵۰۰ ِ گذرای گزارشِ دیسک هنگامِ بایگانیِ verify_evidence

- **[FINDING]** یک بار `GET /api/oversight/disk/status` ۵۰۰ داد: `report()` حجمِ پوشهٔ verify_evidence (حالا هدفِ پاک‌کن) را می‌شمرد و پاک‌کن هم‌زمان پوشه‌ها را پس از آپلود به درایو برمی‌داشت ⇒
  `_size` روی فایلِ ناپدیدشده `FileNotFoundError` می‌داد (همان خطای قدیمی برای scan_v5 هم ممکن بود، فقط کم پیش می‌آمد).
- **[CHANGE]** `disk_janitor._size`: فایلِ ناپدیدشده ۰ حساب می‌شود؛ شمارشِ اقلامِ `kinds` در try. یک تست.
- **[VERIFY]** پس از 16a57c2: ۸۰٫۲٪ ⇐ ۷۸٫۰٪، verify_evidence ۹۷ ⇐ ۷۸٫۵MB و در حالِ کاهش، هشدارِ نادرستِ «درایو وصل نیست» رفت؛ پنلِ `/oversight#disk` با نشانگر، «سهمِ هر بخش»، کارتِ VACUUM و جست‌وجو
  در مرورگرِ واقعی بی‌خطای صفحه.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-22 · API ِ production + مرورگرِ واقعی + pytest

## 2026-11-23 (۱) — فوری PM-INS-0033: «📥 انتقالِ ورود از کرومِ خودِ مالک» (گوگل ورود در مرورگرِ سرور را رد کرد)

- **[OWNER]** (هماهنگ‌کننده، ۲۳:۲۵ دبی ۲۲ نوامبر، فوری؛ پیگیریِ PM-INS-0031) آزمون: Detective-1 ⇒ «ورود با Google» در «🔐 ورودِ یک‌باره» ⇒ گوگل: «این مرورگر یا برنامه ایمن نیست»
  (signin/rejected)؛ ۲۳:۰۵–۲۳:۰۸ بک‌اند چند دقیقه ۵۰۳. تصمیمِ مالک: «راهِ دوم» — آوردنِ نشست از کرومِ خودِ مالک (در ۴ سایت وارد است)، یک کلیک برای هر سایت + توضیحِ
  گام‌به‌گام؛ شرط‌ها: رمزنگاری، جدا برای هر سایت، انقضا و حذفِ یک‌کلیکی، هیچ مقداری در لاگ/کد/چت، بی‌تغییرِ امنیتی در ۴ پروژه. پذیرش: جدولِ ۴ پروژه را خودِ مالک می‌سنجد.
- **[DECISION]** بوک‌مارکلتِ یک‌سایته + بلیتِ یک‌بارمصرف — نه افزونهٔ کروم (نصب و دسترسیِ همیشگی به همهٔ سایت‌ها)، نه کپیِ دستیِ کوکی از DevTools (مقدار از چت/کلیپ‌بورد
  می‌گذرد). بوک‌مارکلت فقط روی همان میزبان اجرا می‌شود، فقط آنچه خودِ صفحه می‌تواند بخواند را می‌خواند (نه رمز، نه کوکی‌های گوگل)، و با **فرمِ POST در زبانهٔ تازه**
  می‌فرستد (نه fetch: CSP/CORS ِ سایت‌ها و نیاز به نشستِ AI Creator را دور می‌زند؛ چیزی در URL نمی‌رود). بلیت: `imp_` + ۲۴ بایت تصادفی، فقط هشِ sha256 روی دیسک،
  ۱۵ دقیقه، یک بار، بسته به یک میزبان (origin ِ دادهٔ رسیده باید همان باشد). مسیرِ عمومی `POST /api/inspector-agent/login/import` در `PUBLIC` چون از سایتِ پروژه می‌آید و
  نشستِ AI Creator ندارد — اعتبارش همان بلیت است؛ فیلدها دستی خوانده می‌شوند (۴۲۲ ِ FastAPI ورودی را برنمی‌گرداند) و لاگ فقط نوعِ خطا را دارد.
  راهِ امن‌تر برای همین هدف (به مالک گفته شد): حسابِ آزمونیِ جدا یا ورودِ ایمیل/رمزِ خودِ هر سایت برای عامل — نیازمندِ تغییر در ۴ پروژه، که مالک نخواست.
- **[CHANGE]** `services/manual_login.py`: `issue_import_ticket`/`consume_import_ticket` (`_import_tickets.json`)، `state_from_browser` (کوکی‌های `document.cookie` ⇐ کوکیِ
  میزبان، localStorage، IndexedDB به شکلِ دقیقِ `storage_state(indexed_db)` ِ Playwright ۱٫۶۵ — keyPath درون‌خطی بی‌`key`)، `import_from_browser` (سقفِ ۶MB)، `list_saved`؛
  `save_state(source=…)`. مسیرها: `POST /login/import-ticket`، `POST /login/import` (صفحهٔ HTML ِ فارسیِ «✅ ورود منتقل شد»/«❌»)، `GET /login/saved`؛ `reap()` ِ مرورگرهای
  زندهٔ رهاشده حالا در `status`/`saved` هم (نه فقط هنگامِ start) — برای حافظهٔ Render (احتمالِ ۵۰۳ ِ ۲۳:۰۵ با Chromium ِ رهاشده). `core/auth.PUBLIC` + دلیل.
  فرانت: `lib/chromeImportBookmarklet.ts`؛ `InspectorLoginPanel.tsx` دکمهٔ «📥 از کرومِ من» ⇐ پنجرهٔ ۳ گامی (بکش به نوارِ بوک‌مارک / سایت را باز کن / یک کلیک)، «📋 کپی»،
  جدولِ همهٔ سایت‌های ذخیره‌شده (منبع، انقضا، 🗑 حذف)؛ `InspectorGuide.tsx` یک جمله برای 📥. هیچ قابلیتی حذف نشد؛ هیچ تغییری در ۴ پروژه.
- **[VERIFY]** `tests/test_pm_ins_0033_chrome_import.py` (۴: یک‌بار‌مصرف و هشِ بلیت، رمزنگاری روی دیسک، شکلِ IndexedDB، ردِ میزبانِ دیگر و بلیتِ منقضی، فهرست و حذف، مسیرِ
  عمومی با بلیت و بقیه پشتِ دیوار). آزمونِ سرتاسریِ محلی با Chromium ِ واقعی: سایتِ نمونه با IndexedDB ِ `firebaseLocalStorageDb` + localStorage + کوکی ⇐ **همان کدِ
  بوک‌مارکلت** ⇐ uvicorn ِ محلی ⇐ «✅ ورود منتقل شد (1 localStorage، 2 IndexedDB، 1 کوکی)» ⇐ زمینهٔ تازه با `state_for_url` هر سه را برگرداند؛ کلیکِ دوم ⇒ «بلیت مصرف‌شده»؛
  هیچ مقداری در لاگِ سرور نبود. بیلدِ فرانت سبز، `check_frontend_api` ۰ ناهم‌خوان.
- **[TODO]** جدولِ پذیرشِ ۴ پروژه (ورود/عکسِ داخلی/کلیکِ عامل/باگِ واقعی) با کرومِ خودِ مالک — از این‌جا ممکن نیست. اگر سایتی نشستش را فقط در کوکیِ HttpOnly دارد، بوک‌مارکلت
  آن را نمی‌بیند (صفحهٔ نتیجه می‌گوید «هیچ نشستی پیدا نشد» یا ورود پس از انتقال کار نمی‌کند) — آن‌وقت گزارش دهید تا راهِ آن سایت جدا ساخته شود.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · pytest + next build + Chromium ِ واقعیِ محلی با کدِ واقعیِ بوک‌مارکلت

## 2026-11-23 (۲) — فوری PM-INS-0034: اسکرینِ پیش‌نمایشِ «بازرس ویژه» در همهٔ مرورگرها بد نمایش داده می‌شد

- **[OWNER]** (فوری، ۰۵:۴۱Z) «تو همه مرورگرا این اسکرین بد نشون داده میشه» — کادر روی اسکرینِ پیش‌نمایشِ Detective-1 › ⚙️ › 🔍 بازرس ویژه؛ عکس: صفحهٔ تیره از قابِ سیاه
  به چپ بیرون زده، زیرِ چت رفته و اسکرولِ افقی ساخته.
- **[FINDING]** ریشه در PM-INS-0031: قابِ اسکرین `aspectRatio: 1.82/1` + `minHeight: min(70vh, 520px)` دارد ولی عرضش `auto` بود؛ در CSS وقتی عرض auto است حداقلِ ارتفاع از راهِ
  نسبت به **حداقلِ عرض** منتقل می‌شود ⇒ ۴۴۸px × ۱٫۸۲ ≈ ۸۱۶px در ستونی ~۷۰۰px (بازتولیدِ کمینه در Chromium: ۸۱۶ در برابرِ ۷۰۰). رفتارِ استانداردِ CSS است، پس در همهٔ مرورگرها.
- **[CHANGE]** `frontend/src/app/projects/[id]/page.tsx`: `width: '100%'`، `maxWidth: '100%'` روی همان قاب (حالتِ عادی؛ «⛶ بزرگ» دست نخورد). عرض از ستون، ارتفاع از نسبت با همان حداقل.
  هیچ قابلیتی حذف نشد.
- **[VERIFY]** فرانت و بک‌اندِ محلی + Chromium ِ واقعی، تبِ «بازرس ویژه»: در عرض‌های ۸۰۰/۱۰۲۴/۱۳۶۰/۱۹۲۰ قاب دقیقاً ۸px داخلِ قابِ سیاه است و اسکرولِ افقی نیست؛ عکسِ «بعد» روی برگه.
  pytest ۹۷۵ سبز (Pillow ِ سیستمیِ این کانتینر خراب بود — نصبِ دوباره، ربطی به کد نداشت)، `npm run build` سبز.
- **[REVERT]** برگرداندنِ همان یک سطرِ style.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · بازتولیدِ کمینه + Chromium ِ محلی در ۴ عرض + pytest + next build

## 2026-11-23 (۳) — فوری PM-INS-0035: «این قسمت کار نمیکنه!!!» — ورودِ گوگل در «🔐 ورودِ یک‌باره»

- **[OWNER]** (فوری، ۰۵:۴۲Z) کادر روی پنجرهٔ «🔐 ورودِ یک‌باره» ِ Detective-1 که روی `accounts.google.com/v3/signin/rejected` مانده: «ورود شما به سیستم ممکن نیست — این مرورگر یا برنامه
  ممکن است ایمن نباشد».
- **[FINDING]** همان ردِ PM-INS-0033: گوگل ورود در Chromium ِ خودکارِ سرور را رد می‌کند؛ «دوباره امتحان کنید» هم همین را برمی‌گرداند. پنجره این را نمی‌شناخت و مالک را بی‌راه
  روی صفحهٔ رد نگه می‌داشت، در حالی که راهِ کارکننده («📥 از کرومِ من») یک دکمهٔ کوچکِ جدا بیرونِ پنجره بود.
- **[DECISION]** مرورگرِ سرور را برای فریبِ تشخیصِ گوگل («stealth»، جعلِ نشانه‌های مرورگر) دست‌کاری **نمی‌کنیم** — دور زدنِ کنترلِ امنیتیِ گوگل است، شکننده است و می‌تواند حسابِ مالک را
  در خطر بگذارد. به‌جایش پنجره ردِ گوگل را می‌شناسد و یک‌کلیک به راهِ درست می‌برد.
- **[CHANGE]** `frontend/src/components/InspectorLoginPanel.tsx`: `googleSigninState(url)` (فقط میزبانِ دقیقِ `accounts.google.com`؛ مسیرِ `/signin/rejected` ⇒ `rejected`)؛ کادرِ زردِ
  «⛔ گوگل ورود در مرورگرِ سرور را رد کرد» با «📥 برو به از کرومِ من (این پنجره بسته می‌شود)» = `cancel()` + `startImport()`؛ روی دیگر صفحه‌های ورودِ گوگل یک راهنمای کوچک؛
  `title` ِ دکمهٔ 🔐 هم همین را می‌گوید. هیچ قابلیتی حذف نشد؛ بک‌اند دست نخورد.
- **[VERIFY]** فرانتِ محلی + Chromium ِ واقعی با پاسخ‌های ساختگیِ `/login/*` (frame.url ⇐ نشانیِ ردِ گوگل): کادر ظاهر شد، دکمه پنجرهٔ زنده را بست (`/cancel` صدا خورد)، بلیت گرفت و
  پنجرهٔ «📥 انتقالِ ورود از کرومِ خودتان» باز شد؛ بی‌خطای صفحه. pytest ۹۷۵ سبز، `npm run build` سبز.
- **[TODO]** [OWNER] پذیرشِ «📥 از کرومِ من» روی ۴ سایت با کرومِ خودِ مالک (همان TODO ِ PM-INS-0033) — از این‌جا ممکن نیست.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · Chromium ِ محلی با پاسخ‌های ساختگی + pytest + next build

## 2026-11-23 (۴) — فوری PM-INS-0036: «نمی‌دانم با دکمهٔ 📥 چه کنم؛ می‌گوید بوک‌مارک بفرست، گنگ است»

- **[OWNER]** (فوری، ۰۵:۴۳Z) کادر روی «📥 از کرومِ من» و خطای «پنجرهٔ ورود بسته شد (بی‌کاری)» زیرِ آن.
- **[FINDING]** پنجرهٔ PM-INS-0033 فرض می‌کرد مالک «بوک‌مارکلت» و «نوارِ بوک‌مارک» را می‌شناسد: نگفته بود نوار را چطور نمایان کند (پیش‌فرضِ کروم پنهان است)، کشیدن تنها راهِ
  اصلی بود، و هیچ بازخوردی نمی‌داد که کار شد یا نه. خطای «بسته شد (بی‌کاری)» مالِ پنجرهٔ 🔐 بود ولی زیرِ 📥 بی‌برچسب می‌ماند.
- **[CHANGE]** `InspectorLoginPanel.tsx`: پنجرهٔ 📥 = یک جملهٔ «چرا» + ۴ کارتِ گام (Ctrl/⌘+Shift+B؛ کشیدنِ دکمه با «کلیک نکنید»؛ `<details>` ِ «راهِ بی‌کشیدن»: 📋 کپی ⇐
  راست‌کلیک «افزودنِ صفحه…» ⇐ Ctrl+V؛ پیوندِ «↗ باز کردنِ سایت»؛ یک کلیک) + نوارِ وضعیتِ زنده: هر ۳ ثانیه `GET /login/status` و تغییرِ `saved_at` ⇒ «✅ ورود رسید — … این پنجره را
  ببندید و 📸/🖱 بزنید». خطای 🔐 با پیشوندِ «🔐» و هنگامِ باز بودنِ 📥 پنهان؛ زیرِ 📥 یک جملهٔ «کِی بزنم». `InspectorGuide.tsx` جملهٔ 📥 به‌روز. بک‌اند دست نخورد؛ هیچ قابلیتی حذف نشد.
- **[VERIFY]** فرانتِ محلی + Chromium ِ واقعی با پاسخ‌های ساختگیِ `/login/*`: ۴ گام و «⏳ منتظرِ کلیکِ شما» دیده شد، `href` ِ دکمه بوک‌مارکلتِ `javascript:` است، «راهِ بی‌کشیدن» باز
  می‌شود؛ پس از تغییرِ `saved_at` در پاسخِ status ظرفِ ۳ ثانیه «✅ ورود رسید» آمد؛ بی‌خطای صفحه. pytest ۹۷۵ سبز، `npm run build` سبز.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · Chromium ِ محلی با پاسخ‌های ساختگی + pytest + next build

## 2026-11-23 (۵) — فوری PM-INS-0037: «نصبِ Bridge» هنوز نشان داده می‌شود؛ رصدِ لاگ واقعاً کار می‌کند؟ تشخیص و راهنما به‌روزند؟

- **[OWNER]** (فوری، ۰۵:۴۵Z) «اگر چیزی نصب هست نباید تا زمانی که نصبش از بین رفته نشان داده شود و همیشه باید رصد شود که اگر نصب از بین رفت دکمه خودکار ظاهر شود…
  الان خیلی شلوغ کرده؛ دکمهٔ خاموش/روشنِ رصد را نمی‌دانم واقعاً کار می‌کند… تشخیص و توضیحِ دکمه‌ها را ببین به‌روزند؛ همه چیز خودکار همیشه به‌روز».
- **[FINDING]** (۱) production: `bridge-status` برای Detective-1 ⇐ `has_bridge:false` (Bridge در ریپو نیست)؛ ولی از PM-INS-0022 پیش‌نمایش خودش Bridge را تزریق می‌کند و «WS: متصل» در
  عکسِ مالک یعنی کار می‌کند — پس «— نصب نیست» + دکمهٔ نارنجیِ «نصب در ریپو» گمراه‌کننده و بی‌لازم بود؛ وضعیت هم فقط یک بار هنگامِ روشن‌شدن خوانده می‌شد.
  (۲) «رصدِ لاگ» دو کار دارد: تحلیلِ کلیک/اسکرول در اسکرین (کار می‌کرد) و پاییدنِ خطای لاگِ بک‌اند — این دومی **کار نمی‌کرد**: interval در closure ِ لحظهٔ شروع
  `inspectorBackendLogs`/`inspectorPaused` ِ کهنه را می‌دید ⇒ لاگ‌های تازه هرگز بررسی نمی‌شدند (و خطای قدیمی می‌توانست هر ۲ ثانیه تکرار شود).
  (۳) نتیجهٔ «🔍 تشخیص» برای حالتِ درستِ «تزریقِ پیش‌نمایش» قرمز نشان داده می‌شد؛ «❔ این دکمه‌ها…» 🔐/📥/تشخیص را نداشت.
- **[CHANGE]** `frontend/src/app/projects/[id]/page.tsx`: وضعیتِ Bridge = اتصالِ زندهٔ WS (`bridgePeerConnected`) + ریپو؛ وصل ⇒ یک خطِ سبزِ «🌉 Bridge: ✅ فعال (ریپو vX | تزریقِ پیش‌نمایش)»
  و دکمهٔ نصب پنهان؛ ۲۵ ثانیه مهلت، بعد اگر وصل نیست (یا بعداً قطع شد) دکمه خودکار برمی‌گردد؛ `checkBridgeStatus` هر ۲ دقیقه (زبانهٔ پیدا). همان دکمهٔ حذف/آپدیتِ ریپو
  وقتی وصل است زیرِ «⚙️ Bridge در ریپو» (جابه‌جا، نه حذف). رصدِ خطای لاگ با `inspectorLiveRef` (مقدارهای زنده) و `lastErrorId` (هر خطا یک بار). رنگِ نتیجهٔ تشخیص برای
  `bridge_source=preview_injection` سبز. راهنمای دکمه‌ها بازنویسی شد. هیچ قابلیتی حذف نشد؛ بک‌اند دست نخورد.
- **[VERIFY]** فرانتِ محلی + Chromium ِ واقعی با WebSocket ِ ساختگی: بی‌Bridge ⇒ «⏳ در انتظار…» بی‌دکمه، پس از ~۲۷ ث «Bridge وصل نشد» + دکمهٔ نصب؛ با `peer_connected` ⇒ فقط
  «✅ فعال (تزریقِ پیش‌نمایش)» و «WS: متصل»، بی‌دکمه؛ بی‌خطای صفحه. production ِ `bridge-status`/`debug-bridge` خوانده شد (فقط خواندنی). pytest ۹۷۵ سبز، `npm run build` سبز.
  رصدِ لاگ پس از اصلاح با خطای واقعیِ بک‌اند در مرورگر آزموده **نشد** (لاگِ Render ِ محلی نیست) — اصلاح با خواندنِ کد و بیلدِ نوع‌دار.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · Chromium ِ محلی + WS ِ ساختگی + API ِ production (خواندنی) + pytest + next build

## 2026-11-23 (۶) — فوری PM-INS-0036 (دورِ ۲): «نشد… هم ورودِ یک‌باره هم ورود با کروم، قاتی کردم» + صفحهٔ «Method Not Allowed»

- **[OWNER]** (فوری، ۰۶:۴۹Z) «نشد ... هم دکمه ورود یک باره هم دکمه ورود به با کروم.. قاتی کردم والا» — عکس: زبانه‌ای روی
  `…/api/inspector-agent/login/import` با `{"detail":"Method Not Allowed"}`.
- **[FINDING]** ایراد از راهنما نبود؛ خودِ سازوکار روی این سایت **هرگز کار نمی‌کرد**. Detective-1 این سربرگ را می‌دهد:
  `Content-Security-Policy: … connect-src 'self' …; form-action 'self'` (از production خوانده شد). بوک‌مارکِ PM-INS-0033 داده را با یک `<form method=POST target=_blank>` به
  سرورِ ما می‌فرستاد ⇒ کروم فرم را می‌بندد («Sending form data … violates … form-action 'self'») و زبانهٔ تازه بی‌POST می‌ماند ⇒ GET ⇒ ۴۰۵. در PM-INS-0033/0036 این با پاسخ‌های
  ساختگی و بی‌CSP سنجیده شده بود، نه روی صفحه‌ای با سربرگ‌های واقعیِ سایت. بازتولید: Chromium ِ واقعی + صفحه‌ای با همان CSP و `COOP: same-origin-allow-popups` ⇒ همان خطای کنسول و زبانهٔ خالی.
  دوم: دو دکمهٔ 🔐 و 📥 هیچ نمی‌گفتند کدام برای کدام سایت است. سوم: بوک‌مارکِ قدیمی در نوارِ مالک مانده و هر بلیت یک‌بارمصرف است — پنجره این را نمی‌گفت.
- **[DECISION]** الگوی امنیتی عوض نشد (بلیتِ یک‌بارمصرفِ ۱۵دقیقه‌ایِ بسته به یک میزبان، مسیرِ PUBLIC ِ موجود). فقط راهِ رسیدنِ داده عوض شد: CSP جلوی ناوبری و `postMessage` را نمی‌گیرد.
  CSP ِ سایتِ پروژه دور زده/سست نمی‌شود و به ریپوی Detective-1 دست زده نشد.
- **[CHANGE]** `frontend/src/lib/chromeImportBookmarklet.ts`: بوک‌مارک اول (هم‌زمان با کلیک) `window.open(<گیرنده>)` می‌زند، داده را جمع می‌کند و پس از پیامِ `ready` ِ همان پنجره با
  `postMessage(…, <مبدأِ ما>)` می‌دهد؛ اگر pop-up بسته شد، پیامِ روشن. `backend/app/api/routes/browser_agent.py`: `GET /api/inspector-agent/login/import` = صفحهٔ گیرندهٔ ایستا (بی‌داده، بی‌راز؛
  همان مسیرِ PUBLIC): فقط از `window.opener` می‌پذیرد، `origin` را با `event.origin` جایگزین می‌کند (گواهیِ مرورگر، نه ادعای داده) و هم‌مبدأ به همان `POST` می‌فرستد؛ بازشدنِ مستقیم
  (بوک‌مارکِ قدیمی) ⇒ توضیحِ فارسیِ «چه کنم» به‌جای ۴۰۵. `InspectorLoginPanel.tsx`: بالای دکمه‌ها «فقط یکی از این دو راه»، «راهِ ۱ — ایمیل و رمز» (🔐)، «راهِ ۲ — گوگل» (📥)؛ در پنجره کادرِ
  «⚠ بوک‌مارکِ قدیمی را حذف کنید…» و نکتهٔ «Pop-up blocked» در گامِ ۴. تستِ تازه در `test_pm_ins_0033_chrome_import.py`. هیچ قابلیتی حذف نشد.
- **[VERIFY]** Chromium ِ واقعی، بک‌اندِ محلی + «سایتِ» محلی با **همان** CSP و COOP ِ Detective-1: بوک‌مارکِ قدیمی ⇒ خطای CSP (بازتولید)؛ بوک‌مارکِ تازه ⇒ زبانهٔ «✅ ورود منتقل شد»
  (۱ localStorage، ۱ IndexedDB، ۱ کوکی) و `/login/saved` نشست را با `source=chrome` نشان داد؛ بازکردنِ مستقیمِ نشانی ⇒ صفحهٔ راهنما. پنل و پنجره روی فرانتِ محلی رندر و دیده شد، بی‌خطای صفحه.
  pytest ۹۷۶ سبز، `npm run build` سبز. **سنجیده‌نشده:** کلیکِ واقعی از نوارِ بوک‌مارکِ کرومِ مالک روی خودِ Detective-1 (خودکارشدنی نیست) — به‌ویژه این‌که کروم pop-up ِ بوک‌مارک را بی‌پرسش باز کند.
- **[REVERT]** `git revert` ِ همین کامیت (بلیت‌ها و نشست‌های ذخیره‌شده دست نمی‌خورند).
- **[TODO]** [OWNER] یک بار روی Detective-1 با بوک‌مارکِ **تازه** امتحان شود؛ بوک‌مارکِ قدیمی از نوار حذف شود.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · Chromium ِ واقعی با CSP/COOP ِ همسانِ سایت + بک‌اندِ محلی + pytest + next build

## 2026-11-23 (۷) — فوری PM-INS-0038: «🖱 عامل» روی quran-web-app گفت «تعداد نتایج: ۰» در حالی که ۶۴ نتیجه هست

- **[OWNER]** (فوری، ۱۵:۱۰Z) آزمونِ زنده: عامل (Gemini 2.5 Flash) «رحمن» را جستجو کرد و نوشت «تعداد نتایج: ۰. اولین آیه پیدا نشد»؛ در کرومِ واردشدهٔ مالک همان جستجو ۶۴ نتیجه دارد.
  خواسته: ۱) عامل پیش از نتیجه‌گیری وضعیتِ صفحه را بسنجد (واردشده؟ «ورود با گوگل»؟ بی‌داده؟ انتظار برای نتیجه) و روی صفحهٔ بی‌داده/واردنشده بگوید «نتیجه قابل اعتماد نیست چون …» نه «۰»؛
  ۲) هر پایان یک خطِ «شواهد» (عنوان/نشانی، وضعیتِ ورود، متنِ دقیقِ خوانده‌شده)؛ ۳) تایپ در کادرِ جستجو/فیلتر بی‌اجازه (ثبت/ارسال/حذف/پرداخت همچنان با اجازه). پذیرش: دو اجرا روی production.
- **[FINDING]** اجرای `0a86273f660f482e` روی production خوانده شد: ۳ گام، بدونِ نشست (`GET /login/saved` ⇒ خالی). بازتولید با Chromium ِ واقعی روی خودِ سایت: مرورگرِ بی‌ورود دکمهٔ «ورود با گوگل» و
  «نتایج: ٠» را نشان می‌دهد (دیتاست در localStorage ِ مرورگرِ مالک است و با درایوِ او همگام می‌شود)، و ۳ درخواستِ دادهٔ صفحه (firebase، سرورِ خودِ برنامه) به‌خاطرِ فهرستِ مجاز مسدود شده بود.
  موتور هیچ‌کدام را به مدل نمی‌گفت و مدل «ندیدم» را «نیست» گزارش کرد. تایپ + Enter در کادرِ جستجو هم مثلِ «ارسالِ فرم» منتظرِ اجازه می‌ماند (۵۲ ثانیه مکثِ گامِ ۲).
- **[DECISION]** مثلِ بقیهٔ ایمنیِ عامل، این هم **در کد** اجرا می‌شود نه فقط در پرامپت: مدلِ ضعیف حتی اگر «۰» بگوید، موتور آن را «واقعیت» ثبت نمی‌کند. فهرستِ مجازِ میزبان‌ها سست نشد؛
  فقط درخواست‌های مسدودشده شمرده و گزارش می‌شوند. «وارد نشده» به‌تنهایی نتیجه را نامطمئن نمی‌کند (سایتِ عمومی با دکمهٔ ورود) — فقط وقتی خوانده «خالی/صفر/پیدا نشد» است.
- **[CHANGE]** `backend/app/services/browser_agent.py`: (۱) `assess_page` در هر گام: ورود (دکمهٔ ورود/خروج، فیلدِ رمز، نشانیِ ورود)، نشانهٔ خالی («نتایج: ۰»، «یافت نشد»، …)، بارگذاری
  (متن، `aria-busy`، شبکهٔ ناآرام) و درخواست‌های دادهٔ مسدودشده ⇒ خطِ `PAGE STATE` در دیدِ مدل + ذخیره در هر گام. (۲) `done`: اول تا آرام‌شدنِ صفحه صبر می‌کند و اگر صفحه پس از خواندن عوض شده
  باشد پایان را نگه می‌دارد و دوباره می‌خواند (تا ۲ بار)؛ فیلدِ `evidence` (یک یادآوری اگر نبود)، سنجشِ متنِ نقل‌شده با خودِ صفحه، و `run.evidence.line` = «شواهد: صفحه … · ورود: … · متنِ خوانده‌شده: «…» ✓/✗».
  خواندهٔ خالی/صفر روی صفحهٔ واردنشده/مسدود/درحالِ‌بارگذاری ⇒ وضعیتِ تازهٔ `unreliable` و خلاصهٔ «⚠️ نتیجه قابل اعتماد نیست چون …» (گفتهٔ مدل با برچسبِ «تأییدنشده» می‌ماند). (۳) پرچمِ `search`
  در `OBSERVE_JS` (کادرِ جستجو/فیلتر بی‌فرم یا تنها فیلدِ یک فرمِ GET، و دکمهٔ همان فرم) ⇒ `needs_confirmation` برایش اجازه نمی‌خواهد؛ فرمِ POST، فرمِ چندفیلدی، واژه‌های ثبت/ارسال/حذف/پرداخت و
  رمز همچنان با اجازه. `routes/browser_agent.py`: پیامِ «بدونِ ورود شروع کرد» به‌روز + `login_note`. `BrowserAgentPanel.tsx`: وضعیتِ «⚠️ نتیجهٔ نامطمئن»، خطِ «🔎 شواهد» زیرِ نتیجه و در گزارشِ
  ‎.md/چت، متنِ راهنما. هیچ قابلیتی حذف نشد.
- **[VERIFY]** ۷ تستِ تازه (`test_browser_agent_page_state_pm_ins_0038.py`، Chromium ِ واقعی + صفحهٔ محلیِ هم‌شکلِ سایت): بی‌ورود ⇒ `unreliable` با دلیل حتی وقتی مدل «۰» می‌گوید و بی‌گامِ اجازه؛
  با نشستِ حاملِ داده ⇒ «٦٤» و `done` با شاهدِ تأییدشده؛ نتیجهٔ دیررس ⇒ پایان نگه داشته و عددِ درست خوانده شد؛ پرچمِ `search` فقط جایی که Enter چیزِ دیگری ثبت نمی‌کند. همان موتور با مدلِ
  ساختگی روی **خودِ** quran-web-app (Chromium ِ واقعی): `unreliable`، «ورود با گوگل» و «نتایج: ٠» در خطِ شواهد، تایپ + Enter بی‌اجازه. گیتِ کامل و پذیرشِ production: در پاسخِ برگه.
  **سنجیده‌نشده از این‌جا:** اجرای دوم با نشستِ منتقل‌شدهٔ مالک (۶۴ نتیجه روی production) — روی سرور هیچ نشستی برای این سایت ذخیره نیست و انتقال فقط از کرومِ خودِ مالک ممکن است.
- **[REVERT]** `git revert` ِ همین کامیت (اجراهای ذخیره‌شده فقط دو فیلدِ اضافه دارند؛ چیزی مهاجرت نمی‌خواهد).
- **[FINDING]** (جانبی، رفع‌نشده) اگر Playwright ِ پایتون بتواند Chromium را **بی** `executable_path` بالا بیاورد (نسخهٔ هم‌خوان با مرورگرِ نصب‌شده)، تستِ موجودِ
  `test_runtime_verify_real_servers.py::TestUiProbeReal::test_click_opens_modal` به‌تنهایی هم آویزان می‌ماند (احتمالاً `browser_pool` ِ مشترک به حلقهٔ رویدادِ تستِ قبلی بسته می‌ماند). با نصبِ
  معمولِ `requirements.txt` آن کلاس skip می‌شود و گیت سبز است (۹۸۳ سبز، ۷ skip). به کدِ این برگه ربطی ندارد؛ در TODO.
- **[TODO]** [OWNER] روی quran-web-app یک بار «📥 از کرومِ من» بزنید و همان کار را دوباره بدهید تا اجرای دومِ پذیرش (۶۴ نتیجه) دیده شود؛ اگر صفحه با نشست هم داده نداشت، میزبان‌هایی که خطِ شواهد
  «مسدود» می‌گوید را در «سایت‌های مجازِ دیگر» بنویسید.
- **[TODO]** آویزان‌شدنِ `TestUiProbeReal::test_click_opens_modal` وقتی Chromium بومی بالا می‌آید بررسی و رفع شود (جداسازیِ `browser_pool` بینِ حلقه‌های رویداد).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-23 · Chromium ِ واقعی (صفحهٔ محلی + خودِ سایت) + اجرای production (خواندنی) + pytest + next build

## 2026-11-24 (۱) — دورِ کاملِ ناظر (اجرای ۱۲): برگهٔ ۳۱ ⇒ منتظرِ مالک؛ اسکنِ محلیِ ناظر دیگر «نرسیدم» را «خراب است» نمی‌گوید

- **[OWNER]** روتینِ زمان‌بندی‌شدهٔ مالک (دورِ کامل، `docs/supervisor/PROMPT.md` v3) با مجوزِ دائمیِ پوش روی `main`.
- **[FINDING]** کارتابل: تنها بدهی برگهٔ ۳۱ (`partial`: جدولِ پذیرشِ ۴ پروژه). روی production هیچ ورودِ ذخیره‌شده‌ای نیست (`GET /api/inspector-agent/login/saved` ⇒ خالی) ⇒ جدول فقط پس از یک بار «📥 از کرومِ من» ِ خودِ مالک پرشدنی است.
- **[VERIFY]** همان کدِ بوک‌مارک (`frontend/src/lib/chromeImportBookmarklet.ts`) در Chromium ِ واقعی روی **خودِ** چهار سایت (Detective-1 و language با CSP + `COOP: same-origin-allow-popups`؛ quran و ALLIN1 بی‌CSP)، گیرنده = سرورِ محلیِ یک‌بارمصرف ⇒ هر چهار «✅ ورود منتقل شد». روی production چیزی نوشته نشد. سنجیده‌نشده: کلیکِ واقعی از نوارِ بوک‌مارکِ کرومِ مالک؛ اجرای بوک‌مارک زیرِ `script-src` ِ بی `unsafe-inline` ِ language.
- **[DECISION]** برگهٔ ۳۱ `needs-owner` با سه گزینهٔ مشخص (📥 برای هر سایت / حسابِ آزمونیِ جدا / بستن با دامنهٔ بی‌ورود) — تکرارِ `partial` با همان توضیح خلافِ قاعدهٔ «کارِ نیمه‌کاره برمی‌گردد» بود و کارِ مانده فقط دستِ مالک است.
- **[FINDING]** `scripts/supervisor/surface_scan.py` ِ محلی «۱۵ شکست» می‌داد در حالی که برنامه ۲۰۰ می‌داد: Playwright با پراکسی، loopback را هم از پراکسی می‌گذراند (`<-loopback>`) و `bypass: "localhost,127.0.0.1"` بی‌اثر می‌ماند ⇒ مرورگر صفحهٔ خطای پراکسی را می‌دید. برای همین هیچ دوری از دورِ ۱ اسکنِ محلی نداشت.
- **[CHANGE]** `scripts/supervisor/browser.py`: `PLAYWRIGHT_DISABLE_FORCED_CHROMIUM_PROXIED_LOOPBACK=1` هنگامِ import (پیش از بالا آمدنِ درایورِ Playwright؛ `setdefault` تا مقدارِ صریحِ محیط حفظ شود). درس: `experiences/playwright-proxy-forces-loopback-through-proxy.md`. کدِ محصول دست نخورد.
- **[VERIFY]** اسکنِ محلی پس از تغییر، بی هیچ متغیرِ دستی: ۱۵ صفحه، ۳۳ نما، ۰ شکست، ۰ خطای صفحه (پیش از تغییر: ۰ نما، ۱۵ شکست). production: ۱۶ صفحه، ۳۶ نما، ۰ شکست، ۰ خطای صفحه (`/projects/[id]` حالا نمونه دارد؛ فقط `/project/[id]` بی‌نمونه است). `pytest` ۹۸۳ قبول / ۷ skip؛ `npm run build` سبز؛ دروازهٔ مستندات سبز.
- **[CHANGE]** ثبت‌های ناظر: `docs/supervisor/RUNLOG.md` (اجرای ۱۲)، `OPEN_ITEMS.md` (#۵ بسته: ورود با گوگل روشن است؛ #۶ دیسک ۸۰٫۴٪ ⇒ ۶۸٫۵٪، شدت «کم»)، `runs.jsonl`، `INVENTORY.md`/`inventory.json` (۱۷ صفحه، ۸۰۲ مسیر API، ۱۱۱ سرویس — بدونِ کاهش).
- **[REVERT]** `git revert` ِ همین کامیت (فقط ابزارِ ناظر و مستندات؛ چیزی مهاجرت نمی‌خواهد).
- **[TODO]** [OWNER] برگهٔ ۳۱: یکی از سه گزینه؛ برگهٔ ۱۲: یک بار «🎬 ضبط» را بزنید.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-24 · Chromium ِ واقعی روی ۴ سایتِ واقعی + اسکنِ محلی ۱۵ صفحه/۳۳ نما + production (خواندنی) + pytest + next build

## 2026-11-24 (۲) — فوری PM-INS-0040: موتور خالق پرامپتِ ورودیِ قبلی را می‌ساخت (شرحِ «تاریخِ شمسی» ⇒ پرامپتِ «ماشین‌حساب»)

- **[OWNER]** (فوری، هماهنگ‌کننده، ۰۸:۳۸Z) آزمونِ زنده در `/creator`: نام «test-shamsi-date-converter» و شرحِ تبدیلِ تاریخِ شمسی↔میلادی؛ «🪄 تولید پرامپت قوی» و سه بار «🔄 بازتولید» (هر بار ۲۰۰)
  ⇒ هر بار پرامپتِ «ماشین‌حسابِ تک‌صفحه‌ای» (۱۵ بار «ماشین‌حساب»، ۰ بار «شمسی») با «🧭 هدف اصلی» = متنِ آزمونِ ۱۸ نوامبر، در حالی که کادرها مقدارِ درست داشتند.
  خواسته: ۱) پرامپت فقط از ورودیِ فعلیِ فرم؛ یادداشت/پیش‌نویسِ قبلی فقط اگر صریحاً به همین پروژه وصل است و دیدنی/پاک‌کردنی در فرم. ۲) خودسنجی: پرامپتِ ناهم‌موضوع ⇒ هشدار و نساختن.
  ۳) پذیرش: همین شرح ⇒ پرامپتِ تاریخِ شمسی ⇒ ساخت با DeepSeek ⇒ سنجشِ مرورگریِ خودِ مالک.
- **[FINDING]** سرور بی‌تقصیر است: `POST /api/simple/projects/idea-to-prompt` روی production با همان نام و شرح و `deepseek-chat` ⇒ «مبدل تاریخ شمسی ↔ میلادی»، ۷ بار «شمسی»، ۰ بار «ماشین‌حساب». در کد هیچ
  یادداشت/پیش‌نویس/کشِ ذخیره‌شده‌ای به این مسیر نمی‌رسد («🧭 هدف اصلی» عیناً همان `idea` ِ درخواست است؛ `creator-draft-…` فقط شناسهٔ آپلودِ همان بارِ صفحه است). پس درخواست خودش شرحِ قدیمی را برده بود.
- **[FINDING]** علت، بازتولیدشده در Chromium ِ واقعی روی **فرانت‌اندِ production** (فراخوانیِ AI ساختگی، چیزی نوشته نشد): کادرهای نام و شرح «کنترل‌شده»‌اند؛ اگر مقدارشان بی‌رویدادِ React عوض شود
  (پرکنندهٔ خودکار، افزونه، عاملِ مرورگر که `value` را مستقیم می‌نویسد) کادر مقدارِ تازه را **نشان می‌دهد** ولی state همان متنِ قبلی (ماشین‌حساب) می‌ماند و همان فرستاده می‌شود:
  کادر = «test-shamsi-date-converter / صفحهٔ وب تک‌فایلی…»، درخواست = «test-calculator / ماشین‌حساب تک‌صفحه‌ای…». صفحه هم هیچ‌جا نمی‌گفت پرامپت از چه ورودی‌ای ساخته شده.
- **[FINDING]** دو راهِ دیگرِ «ساختنِ پرامپتِ کهنه» در همان صفحه: (الف) اگر بازتولید شکست می‌خورد، پرامپتِ قبلی روی صفحه می‌ماند و «✅ تأیید و ساخت» همان را می‌ساخت؛ (ب) اگر پس از تولیدِ پرامپت
  نام/شرح عوض می‌شد، پرامپتِ قبلی بی‌هشدار ساخته می‌شد. (ج) جانبی: «🔄 بازتولید» مدل‌ها را می‌چرخاند ولی درخواست را با ترتیبِ **قبل** از چرخش می‌فرستاد (closure ِ کهنه).
- **[DECISION]** سه لایه، مرزِ واقعی سمتِ سرور: فرم خودِ کادر را می‌خواند؛ ورودیِ هر پرامپت دیدنی و پاک‌کردنی است؛ سرور پرامپتِ ناهم‌موضوع را نمی‌سازد (۴۰۹). خودسنجی واژه‌ای است (بی‌هزینه و قطعی، نه یک
  فراخوانیِ دیگرِ مدل) و «نشد بسنجم» (`unchecked`: ورودیِ خیلی کوتاه، یا ورودیِ لاتین و پرامپتِ فارسی) را از «سالم است» جدا می‌گوید. چون سنجشِ واژه‌ای می‌تواند اشتباه کند، بن‌بست نساختم: کاربر پس از
  دیدنِ هشدار می‌تواند با تیکِ صریحِ «خودم خواندم؛ همین را بساز» ادامه دهد (`topic_override`) — بی‌هشدار هرگز ساخته نمی‌شود. «یادداشت/پیش‌نویسِ قبلی» ای برای وصل‌کردن وجود نداشت؛ چیزی حذف نشد.
- **[CHANGE]** `frontend/src/app/creator/page.tsx`: `readForm()` مقدارِ خودِ کادرها را (با ref) می‌خواند و state را هم‌گام می‌کند — تولید، بازتولید و ساخت همه از همین؛ پیش از هر تولید پرامپتِ قبلی کنار می‌رود؛
  کادرِ «📥 این پرامپت فقط از همین ورودی ساخته شد» (نام + شرحی که **سرور** می‌گوید از آن ساخت) با «🗑 پاک‌کردنِ این پرامپت»؛ هشدارِ قرمز و قفلِ «✅ تأیید و ساخت» وقتی فرم با ورودیِ پرامپت فرق دارد یا
  خودسنجی رد کرده؛ خطِ «✓ خودسنجی: هم‌موضوع (٪)»؛ بازتولید با ترتیبِ چرخیدهٔ مدل‌ها؛ عنوانِ «🪄 پرامپت قوی تولید شد» در حالتِ روشن دیدنی شد (سفید روی سفید بود).
  `backend/app/services/creator_idea_to_prompt.py`: `topic_check(source, generated)` (کلیدواژه‌های متمایزِ ورودی بدونِ واژه‌های عمومی مثلِ «صفحه/وب/HTML/تست»، تطبیقِ واژه‌ای نه زیررشته‌ای تا «تاریخچه» جای
  «تاریخ» قبول نشود، آستانهٔ ۴۰٪)؛ خروجیِ مرحلهٔ ۱ حالا `topic_check`، `source_idea`، `source_name` دارد و ناهم‌موضوعی اولین هشدار است؛ سنجش با متنِ **خودِ کاربر** است نه متنِ افزودهٔ پروژه‌های مرجع/پیوست.
  `backend/app/api/routes/simple_projects.py`: `POST /projects/create` اگر شرحِ فرم و `structured_prompt.full_prompt_text` هم‌موضوع نباشند ⇒ ۴۰۹ `prompt_topic_mismatch` (مگر `topic_override`).
- **[VERIFY]** `tests/test_pm_ins_0040.py` (۱۲ تست: موردِ خودِ مالک ⇒ `mismatch`؛ واژه‌های عمومیِ مشترک کافی نیست؛ دو درخواستِ پیاپی در هم نشت نمی‌کنند؛ مدلِ منحرف ⇒ هشدار؛ ساخت ⇒ ۴۰۹ و با override عبور).
  آستانه روی ۳ پرامپتِ واقعیِ production (DeepSeek) سنجیده شد: هم‌موضوع ۰٫۹۱–۱٫۰، ناهم‌موضوع ۰٫۰۹–۰٫۲۷. Chromium ِ واقعی روی نسخهٔ محلی، همان سناریوی شکست: درخواست = «test-shamsi-date-converter» +
  شرحِ شمسی ✓؛ کادرِ ورودی دیدنی ✓؛ تغییرِ شرح ⇒ هشدار و قفل ✓؛ بازتولید ⇒ ورودیِ تازه ✓؛ خودسنجیِ رد ⇒ قفل، با تیک باز ✓؛ پاک‌کردن ⇒ پرامپت رفت و فرم ماند ✓؛ ۰ خطای صفحه.
  `pytest` ۹۹۵ قبول / ۷ skip؛ `npm run build` سبز. پذیرشِ production (پرامپت + ساخت با DeepSeek): در پاسخِ برگه.
  **سنجیده‌نشده:** این‌که هماهنگ‌کننده دقیقاً با چه ابزاری کادرها را پر کرده بود (فقط همین سازوکار بازتولید شد و هیچ راهِ دیگری برای رسیدنِ متنِ قدیمی به درخواست در کد نیست).
- **[REVERT]** `git revert` ِ همین کامیت (فیلدهای تازهٔ پاسخ اختیاری‌اند؛ چیزی مهاجرت نمی‌خواهد).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-24 · بازتولید روی فرانت‌اندِ production + Chromium ِ واقعی روی نسخهٔ محلی + ۳ پرامپتِ واقعیِ DeepSeek + pytest + next build

## 2026-11-24 (۳) — PM-INS-0040: پذیرشِ production و پاسخِ برگه

- **[VERIFY]** پس از دیپلویِ `20d307d` (هر دو سرویس live)، از خودِ `/creator` ِ production در Chromium ِ واقعی و با همان سناریوی شکست (متنِ ماشین‌حساب تایپ‌شده، متنِ شمسی بی‌رویداد در کادر): درخواست = «test-shamsi-date-converter» +
  شرحِ شمسی با `deepseek-chat`؛ پرامپت ۷٬۳۳۰ نویسه، «شمسی» ۱۲ بار، «ماشین‌حساب» ۰ بار، «✓ خودسنجی ۱۰۰٪ از ۸ کلیدواژه». پرامپتِ ماشین‌حساب + شرحِ شمسی به `POST /projects/create` ⇒ ۴۰۹ `prompt_topic_mismatch` (چیزی ساخته نشد).
  «✅ تأیید و ساخت پروژه» ⇒ ۱۶۱ ث ⇒ `proj_1737dad5` (static-web، ۷ فایل). برگه با `fixed` و تصویرِ همان پنل پاسخ داده شد.
- **[FINDING]** خودِ پروژهٔ ساخته‌شده هم‌موضوع است ولی **سبز نیست**: خودسنجیِ موتور پس از ۳ دور ۹/۲۴ تست و سناریوی ۲۷/۴۰ (۱۴۰۳/۱/۱ ⇒ 2024-04-19 به‌جای 2024-03-20؛ ۳۰ اسفندِ غیرکبیسه رد نمی‌شود). کیفیتِ کدِ تولیدیِ مدل در
  الگوریتمِ تقویم است، بیرون از دامنهٔ این برگه؛ پروژه دست‌نخورده ماند تا سنجشِ مالک روی خروجیِ واقعی باشد. در پاسخِ برگه صریح گفته شد.
- **[FINDING]** (محیط) در این کانتینر `python`/`python3` = ۳٫۱۱ بی‌pytest و وابستگی‌ها روی ۳٫۱۳ نصب می‌شوند؛ سه تستِ runtime-verify که `python -m pytest` را صدا می‌زنند فقط به همین دلیل رد می‌شدند. با `PATH` ِ موقت
  (python ⇒ ۳٫۱۳) کلِ گیت سبز شد (۹۹۵ قبول / ۷ skip). کدِ ریپو برای این دست نخورد.
- **[TODO]** [OWNER] `/project/proj_1737dad5` را در مرورگر بسنجید؛ اگر می‌خواهید موتور خالق روی این پروژه تا سبز برسد («اجرا و اصلاح تا سبز» یا مدلِ قوی‌تر)، برگهٔ جدا.
- **[TODO]** نوعِ پروژه در فرمِ `/creator` پیش‌فرضِ «fastapi» است و برای شرحِ «فقط HTML/CSS/JS» هم همان فرستاده می‌شود (قیدها خروجی را درست می‌کنند ولی مدل در هشدارها سردرگم می‌شود) — پیش‌فرضِ «تشخیصِ خودکار» بررسی شود.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-24 · Chromium ِ واقعی روی production (پرامپت + ساخت با DeepSeek) + خواندنِ `selfcheck` ِ پروژه از API

## 2026-11-24 (۴) — PM-INS-0039 (فوری): وضعیتِ تجربه‌ها از متنِ خودشان؛ `/command-room` ⇒ `/oversight`

- **[OWNER]** برگهٔ فوریِ `PM-INS-0039` (وارسیِ ریزِ هماهنگ‌کننده): ۱) در مرکز دانش تقریباً همهٔ تجربه‌ها «unknown» اند و فیلترِ «وضعیت» بی‌فایده است؛ وضعیت هنگامِ استخراج از متن تعیین شود و unknownهای فعلی
  یک‌بار (ارزان، بی‌حذف) دسته‌بندی شوند؛ «unknown» فقط وقتی بماند که شاهدی نیست. ۲) `/command-room` صفحهٔ ۴۰۴ می‌دهد؛ redirect به `/oversight`. پذیرش: شمارِ پیش/پس + نمونه.
- **[FINDING]** شمارِ production پیش از تغییر (`GET /api/knowledge-center/entries`): کل ۳۹۳ — unknown ۳۴۲، solved ۴۴، partial ۷. ریشه: `sync_from_projects` وضعیت را **فقط** از کلیدِ `resolution_status` ِ سرآیند می‌خواند؛
  تجربه‌هایی که agent پس از یک تسک می‌نویسد (۳۴۳ تا با `source.type: claude-code-task`) آن کلید را ندارند — قالبِ `experiences/README.md` ِ خیلی از مخزن‌ها هم آن را نخواسته. پس «unknown» یعنی «کسی نپرسید»، نه «معلوم نیست».
- **[FINDING]** `/command-room` در کد فقط در یک توضیحِ `assistant.py` آمده و هیچ پیوندی به آن نیست؛ ۴۰۴ از حدسِ طبیعیِ نامِ «اتاق فرمان» می‌آید.
- **[DECISION]** وضعیت را **قاعده‌ای و از متنِ کاملِ فایل** تعیین کردم، نه با یک فراخوانیِ مدل برای هر ۳۴۲ فایل: بی‌هزینه، تکرارپذیر، و هر حکم یک جملهٔ «شاهد» دارد که در کاتالوگ دیده می‌شود. مدلِ ارزان **فقط** برای متنِ دوپهلو
  (هم راه‌حل دارد هم نشانهٔ صریحِ ناتمامی) پرسیده می‌شود، با سقفِ ۶۰ پرسش در هر سینک؛ بی‌مدل یا پاسخِ بی‌قالب ⇒ همان `partial` ِ محتاط (قاعدهٔ خودِ README: «مطمئن نیستی ⇒ partial»). سرآیندِ نویسنده هرگز بازنویسی نمی‌شود.
  «حل نشد» در روایتِ تلاش‌های شکست‌خورده (Pitfalls) نشانهٔ ناتمامی **نیست**؛ فقط سرفصلِ «Open questions/TODO/ناتمام/…» و جمله‌های صریح («هنوز حل نشده»، «still unresolved») شمرده می‌شوند.
- **[CHANGE]** `backend/app/services/knowledge_status.py` (تازه): `infer_resolution_status(meta, content) → (status, source, evidence)` — سرآیند ⇒ بلوکِ «Resolution / Status: …» ⇒ بخشِ راه‌حلِ واقعی (≥۸۰ نویسه، بیرون از بلوکِ کد) ⇒
  solved؛ بی‌راه‌حل + جملهٔ صریحِ ناتمامی ⇒ open؛ راه‌حل + نشانهٔ ناتمامی ⇒ `ambiguous`؛ بی‌شاهد ⇒ unknown (با فهرستِ سرفصل‌های فایل در شاهد، تا قاعدهٔ جاافتاده پیدا شود).
  `knowledge_center_service.py`: سینک وضعیت را با همین تعیین می‌کند و `status_source`/`status_evidence`/`status_checked_hash` را کنارِ هر ورودی نگه می‌دارد؛ **دسته‌بندیِ یک‌بارهٔ قدیمی‌ها** = فایلِ بی‌تغییری که هنوز
  `status_checked_hash` ندارد یک‌بار دوباره خوانده می‌شود (نه `updated_at` عوض می‌شود، نه پردازشِ AI دوباره راه می‌افتد، نه چیزی حذف می‌شود)؛ فایلی که خوانده نشد دست‌نخورده می‌ماند و دورِ بعد دوباره تلاش می‌شود
  («نتوانستم بخوانم» ≠ «خالی است»)؛ نتیجهٔ سینک `reclassified` و `resolutions` دارد. بافتِ «دستیار»/بازرس حالا وضعیتِ هر تجربه را می‌گوید و می‌خواهد تجربهٔ حل‌نشده «راه‌حلِ قطعی» معرفی نشود.
  `frontend/src/app/knowledge-center/page.tsx`: شاهدِ وضعیت در جزئیات و روی نشانِ کارت (title). `frontend/next.config.js`: `redirects()` ⇒ `/command-room` و `/command-room/*` به `/oversight` (۳۰۷، query حفظ می‌شود).
- **[VERIFY]** `tests/test_knowledge_status.py` (۱۷ تست: قاعده‌ها، «Pitfalls ناتمام نمی‌کند»، بلوکِ کد شاهد نیست، هر ۷ تجربهٔ همین مخزن دسته‌بندی می‌شود، سینکِ تازه، دسته‌بندیِ یک‌باره بی‌حذف، فایلِ خوانده‌نشده، مسیرِ مدل، بافتِ دستیار،
  redirect). `pytest` ۱۰۱۲ قبول / ۷ skip؛ `npm run build` سبز؛ نسخهٔ محلی: `/command-room` ⇒ ۳۰۷ `/oversight`، `/command-room/x?tab=a` ⇒ `/oversight?tab=a`. شمارِ پس از دیپلوی و نمونه‌ها: در بخشِ بعدیِ همین دفتر و پاسخِ برگه.
  **سنجیده‌نشده پیش از دیپلوی:** متنِ تجربه‌های مخزن‌های دیگر (این نشست فقط به همین مخزن دسترسی دارد و API ِ کاتالوگ متنِ فایل را نمی‌دهد) — قاعده‌ها روی قالبِ مشترک و ۷ فایلِ همین مخزن آزموده شدند.
- **[FINDING]** (محیط) در این کانتینر `pip` مالِ پایتونِ ۳٫۱۳ است و `python`/`python3` = ۳٫۱۱؛ `pip install -r` وابستگی‌ها را جای دیگری می‌ریزد و Pillow ِ سیستمی برای ۳٫۱۱ خراب است (۶ تستِ GIF/MP4 قرمز، روی `main` ِ دست‌نخورده هم).
  با `python -m pip install` (و نصبِ دوبارهٔ Pillow برای همین مفسر) کلِ گیت سبز شد؛ کدِ ریپو برای این دست نخورد. `PROMPT.md` §۰ هنوز `pip install` می‌گوید.
- **[TODO]** `docs/supervisor/PROMPT.md` §۰ و `URGENT_PROMPT.md` §۱: `pip install` ⇒ `python3 -m pip install` (تغییرِ نسخه‌دارِ پرامپت، کارِ دورِ کامل).
- **[REVERT]** `git revert` ِ همین کامیت؛ فیلدهای تازهٔ ایندکس اختیاری‌اند و سینکِ بعدی با کدِ قبلی دوباره فقط سرآیند را می‌خواند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-24 · شمارِ پیش از API ِ production + ۱۷ تستِ تازه + pytest ۱۰۱۲ + next build + redirect روی نسخهٔ محلی

## 2026-11-24 (۵) — PM-INS-0039: پذیرشِ production، شمارِ پیش/پس، و آنچه ماند

- **[VERIFY]** پس از دیپلویِ `75714ca` (هر دو سرویس live): `/command-room` ⇒ ۳۰۷ `/oversight` و `/command-room/x?tab=tasks` ⇒ `/oversight?tab=tasks` روی فرانت‌اندِ production. سینکِ خودکارِ پس از بالا آمدن، دسته‌بندیِ یک‌باره را
  خودش انجام داد (`last_sync.reclassified = 319`، ۰ ورودی حذف، ۱ تجربهٔ تازه = همین درسِ امروز). شمارِ production (`GET /api/knowledge-center/entries`، کلِ کاتالوگ نه نمونه):
  **پیش** ۳۹۳ = unknown ۳۴۲ · solved ۴۴ · partial ۷ ⇒ **پس** ۳۹۴ = solved ۳۵۳ · partial ۱۷ · unknown ۲۴. منبعِ حکم‌ها: متنِ فایل ۳۰۶ · سرآیند ۵۲ · بلوکِ Resolution ۳ · مدل ۱ · دوپهلو (بی‌پاسخِ مدل ⇒ partial) ۸ · بی‌شاهد ۲۴.
  نمونهٔ خودِ برگه («A weaker match gets its own review-only lane…»، ALLIN1) ⇒ solved، شاهد: «بخشِ راه‌حل دارد (💡 راه‌حل / Solution، ۸۷۵ نویسه) و هیچ نشانهٔ ناتمامی در متن نیست».
- **[FINDING]** ۲۴ «unknown» ِ مانده **بی‌متن نیستند**؛ قاعده شکلشان را نشناخت (شاهدِ هر کدام سرفصل‌هایش را نوشته): الف) ۱۵ فایلِ trading-system و ۴ فایلِ ALLIN1 که فقط یک سرفصلِ عنوان یا «Problem / Cause / Rule» دارند؛
  ب) ۵ فایلِ ALLIN1 بی‌هیچ سرفصل؛ ج) `detective/a-status-that-cannot-lie.md` که بخشِ «💡 راه‌حل» دارد ولی متنش زیرِ زیرسرفصل‌های `###` است و قاعده فقط متنِ مستقیمِ زیرِ سرفصل را می‌شمرد — **باگِ قاعده**.
  پس وعدهٔ «unknown فقط وقتی شاهدی نیست» هنوز برای این ۲۴ تا برقرار نیست.
- **[FINDING]** از ۸ حکمِ «دوپهلو ⇒ partial» دست‌کم ۵ تا مثبتِ کاذب‌اند: «still open» در آن‌ها نقلِ یک حالتِ داده است («each field is answered or still open») یا نامِ یک ابزار («تکمیلِ ناتمام‌ها»)، نه وضعیتِ خودِ مسئله.
  مدل فقط برای ۱ مورد جواب داد؛ این‌که ۸ موردِ دیگر چرا بی‌پاسخ ماندند (مدل نبود / زمان‌بر شد / پاسخِ بی‌قالب) **سنجیده نشد** — در لاگِ سرور `model status check skipped` است.
- **[DECISION]** سقفِ زمانِ دورِ فوری (~۴۰ دقیقه) پر شد؛ برگه با `partial` بسته شد تا دورِ بعد برگردد، نه `fixed`. دو برگهٔ دیگرِ صفِ فوری به اجرای بعد ماند.
- **[TODO]** (دورِ بعدِ همین برگه) ۱) زیرسرفصل‌های یک بخشِ راه‌حل جزوِ همان بخش شمرده شوند؛ ۲) سرفصلِ «Rule/Rules» شاهدِ درسِ قابلِ‌اعمال باشد؛ ۳) فایلِ بی‌شاهد ولی دارای متن (≥۳۰۰ نویسه) به مدلِ ارزان داده شود (با سقفِ تلاش)؛
  ۴) جملهٔ «still open» فقط وقتی دربارهٔ خودِ مسئله است شمرده شود، و دلیلِ بی‌پاسخ‌ماندنِ مدل در `status_evidence` بیاید؛ ۵) نسخهٔ قاعده کنارِ `status_checked_hash` تا با عوض‌شدنِ قاعده، ورودی‌ها یک‌بار دوباره سنجیده شوند.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-24 · شمارِ کاملِ کاتالوگ و شاهدِ هر ۲۴+۱۷ ورودی از API ِ production + redirect روی فرانت‌اندِ production + عکسِ `/knowledge-center`

## 2026-11-25 (۱) — فوری PM-INS-0041: «🔧 اجرا و اصلاح تا سبز» همگرا نمی‌شد — ریشه‌یابی، تغییرِ راهبرد و اعلامِ «همگرا نشد»

- **[OWNER]** برگهٔ فوریِ `PM-INS-0041` (هماهنگ‌کننده، ۱۶:۴۳ دبی ۲۴ نوامبر): پروژهٔ `test-shamsi-coordinator` (`proj_395902a5`، DeepSeek) در پیش‌نمایش درست است و سناریوی مرورگر ۳۱/۳۱، ولی
  `npm test` ‏۱۵/۲۳ و همان ۸ تست قبل و بعد از «اجرا و اصلاح تا سبز» (۳+۳ دور) رد ماند. خواسته: ۱) حلقه وقتی دو دور پشتِ هم همان تست‌ها رد می‌شوند راهبرد را عوض کند (ریشه: تست غلط است یا کد) و اگر
  نتوانست صریح بنویسد «همگرا نشد، علتِ احتمالی …»؛ ۲) همین پروژه تا سبز برسد و بگوییم کدام طرف غلط بود.
- **[FINDING]** (کدام طرف غلط بود) zip ِ production را گرفتم و `node --test` را خودم اجرا کردم (۱۵/۲۳، همان ۸ تا). **تست‌ها غلط‌اند، نه کد:** `js/shamsi.js` خروجیِ تبدیل را `{gy, gm, gd}` /
  `{jy, jm, jd}` برمی‌گرداند و `js/app.js` و صفحه با همین کار می‌کنند؛ `tests/shamsi.test.js` با فرضِ `{year, month, day}` نوشته شده. سه تستِ «کیس الزامی» مستقیم روی همین می‌شکنند؛ پنج تای دیگر
  (`NaN !== 86400000`، «تاریخ میلادی نامعتبر است») دنبالهٔ همان‌اند (`g.year` ⇒ `undefined`). محاسبه درست است.
- **[FINDING]** (چرا حلقه نمی‌فهمید) `run_tests` فقط ۴۰۰۰ نویسهٔ **آخرِ** خروجی را نگه می‌داشت و فهرستِ ردشده‌ها از همان دُم ساخته می‌شد: مدل از ۸ ردشده فقط ۴ تای آخر را می‌دید — دقیقاً همان‌هایی که
  علت را نمی‌گویند («NaN»، «نامعتبر») — و ۴ تای اول که `expected {year…}` / `actual {gy…}` را نشان می‌دادند بریده می‌شد (در گزارشِ production هم همین ۴ تا آمده). مقدارِ چندخطیِ `expected:`/`actual:`
  (شیء) هم اصلاً خوانده نمی‌شد. و هیچ سنجشی برای «همان تست‌ها دوباره رد شد» نبود: هر دور همان درخواست، تا سقفِ دورها.
- **[CHANGE]** `services/creator_selfcheck.py`: `failed_cases` (ردشده‌ها از **کلِ** خروجی، ساخت‌یافته، با شیءِ چندخطی) + `describe_failure` (وقتی کلیدهای expected و actual هیچ اشتراکی ندارند:
  «⚠ نامِ فیلدها جور نیست: تست … می‌خواهد ولی کد … برمی‌گرداند») + `likely_cause` (حدسِ قطعی از روی خودِ خروجی: ناسازگاریِ شکلِ خروجی / تابع یا ماژولِ ناموجود / «مرورگر سبز ولی تست نه») +
  `module_api` (آنچه کد واقعاً export می‌کند). `run_tests` حالا `failing_names`، `failures`، `likely_cause` می‌دهد. `fix_loop`: تستی که در دو گزارشِ پشتِ هم رد است «گیرکرده» است ⇒ دورِ بعد
  `strategy: root_cause` با پرامپتِ دیگر (`_diagnose_prompt`: فقط تست‌های گیرکرده با خروجیِ کامل، شواهدِ مرورگر، حدسِ ماشینی، exportهای واقعی؛ خطِ اولِ جواب باید `ROOT: test|code|both — دلیل` باشد
  و در `diagnosis` ِ همان دور ثبت می‌شود). اگر دورِ ریشه‌یابی هم همان تست‌ها را تکان نداد حلقه **می‌ایستد** (نه N دورِ یکسان) و `not_converged` برمی‌گرداند: تست‌ها، تعدادِ دورها، تشخیصِ مدل، «علتِ
  احتمالی». `simple_creator.run_selfcheck`: `prev_failing` از پایانِ اجرای قبل ⇒ فشارِ دومِ دکمه از همان اول با راهبردِ ریشه‌یابی شروع می‌کند. فرانت `CreatorSelfcheckPanel`: وضعیتِ قرمزِ
  «🛑 همگرا نشد — …» با «🔎 علتِ احتمالی»، تشخیصِ مدل و فهرستِ تست‌های گیرکرده؛ در گزارشِ دور به دور «🔎 تغییرِ راهبرد».
- **[DECISION]** قاعدهٔ «تستی که قبول بود حذف/ضعیف نشود» دست‌نخورده ماند؛ دورِ ریشه‌یابی فقط اجازهٔ اصلاحِ **همان تستِ ردشده با همان نام** را می‌دهد. `not_converged` فیلدِ تازه است (نه `verdict` ِ
  تازه) تا مصرف‌کننده‌های فعلیِ `verdict` بی‌تغییر بمانند. ایست پس از **یک** دورِ ریشه‌یابیِ بی‌اثر: دورِ بیشتر فقط هزینهٔ مدل است و مالک همان ۳+۳ دورِ بی‌حاصل را دیده بود.
- **[VERIFY]** `tests/test_creator_selfcheck.py` ‏۱۸ ⇒ ۲۲: ردشده‌ها از کلِ خروجی و نام‌بردنِ ناسازگاریِ API (با خروجی‌ای که دُمش آن را ندارد)؛ دو دورِ یکسان ⇒ `root_cause` و سبز؛ مدلِ بی‌اثر ⇒ ۲ فراخوانی
  به‌جای ۵ و `not_converged` با علت؛ فشارِ دوم با راهبردِ دیگر شروع می‌شود. روی خودِ فایل‌های production (کپیِ محلی، مدلِ ساختگیِ بی‌اثر، Chromium ِ واقعی): دورِ ۰ هر ۸ ردشده با جزئیات، دورِ ۲
  `root_cause`، سناریو ۳۱/۳۱، `likely_cause` = «تست فیلدهای day, month, year می‌خواهد ولی کد gd, gm, gy برمی‌گرداند». کلِ بک‌اند ۱۰۱۹ قبول / ۴ skip؛ `npm run build` سبز.
  سنجشِ production (همان پروژه با DeepSeek تا سبز) در ورودیِ بعد.
- **[FINDING]** (محیطِ ناظر) در این کانتینر `pip` مالِ Python ‏۳٫۱۳ است و `python3` ‏۳٫۱۱ — `pip install -r` بی‌خطا تمام می‌شود ولی `fastapi`/`pytest` برای `python3` نصب نمی‌شود؛ باید `python3 -m pip`
  (همان که `scripts/ship.sh` می‌زند). تست‌های مرورگریِ خودسنجی هم بی `SELFCHECK_CHROMIUM_PATH` و `PLAYWRIGHT_DISABLE_FORCED_CHROMIUM_PROXIED_LOOPBACK=1` این‌جا skip می‌شوند (با آن‌ها ۲۲/۲۲).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-25 · `node --test` روی zip ِ production + pytest (۱۰۱۹) + شبیه‌سازیِ حلقه روی همان فایل‌ها با Chromium + `npm run build`

## 2026-11-25 (۲) — PM-INS-0041: پذیرشِ production روی خودِ `proj_395902a5` — تست‌ها ۳۱/۳۱ و سناریو ۳۱/۳۱، ولی حکمِ موتور «🟡» است نه «✅»

- **[VERIFY]** پس از دیپلویِ `77a6896` (هر دو سرویس live)، یک «اجرا و اصلاح تا سبز» با DeepSeek روی همان پروژه (`POST /api/simple/projects/proj_395902a5/selfcheck`، ۳ دور، ۹۵ ث):
  دورِ ۰ ‏۱۵/۲۳ — این بار **هر ۸** ردشده با جزئیات و «⚠ نامِ فیلدها جور نیست: تست day, month, year می‌خواهد ولی کد gd, gm, gy برمی‌گرداند» به مدل رسید ⇒ دورِ ۱ (`fix`) ‏**۲۲/۲۳** (پیش‌تر ۳+۳ دور روی ۱۵/۲۳
  مانده بود) ⇒ همان یک تست دو دور پشتِ هم رد ⇒ دورِ ۲ `root_cause` با تشخیصِ ثبت‌شده «تست غلط بود — ۱۴۰۳ کبیسه است، بینِ ۱۴۰۳/۱۲/۲۹ و ۱۴۰۴/۱/۱ روزِ ۱۴۰۳/۱۲/۳۰ هست، فاصله ۴۸ ساعت است نه ۲۴» ⇒ ‏**۳۱/۳۱**،
  سناریو ۳۱/۳۱، ۰ خطای صفحه. دورِ ۳ بدتر کرد (۲۱ تست) و **دورِ ۲ برگردانده شد** (`restored_round=2`).
- **[VERIFY]** مستقل از گزارشِ موتور: zip ِ تازهٔ production ⇒ `node --test` ‏۳۱/۳۱. خودِ `js/shamsi.js` ِ production با Node: ۱۴۰۳/۱۲/۳۰ ⇒ 2025-03-20 پنج‌شنبه · ۱۴۰۲/۱۲/۳۰ ⇒ «سال 1402 کبیسه نیست؛ ۳۰ اسفند در سال
  غیرکبیسه وجود ندارد.» · ۱۴۰۳/۱/۱ ⇒ 2024-03-20 چهارشنبه · 2025-03-21 ⇒ ۱۴۰۴/۱/۱ جمعه · 2024-12-31 ⇒ ۱۴۰۳/۱۰/۱۱ · 2025-02-29 ⇒ خطای فارسی. عکسِ `/project/proj_395902a5` از production گرفته و دیده شد.
- **[CORRECTION]** (به ورودیِ ۱ همین تاریخ) «تست‌ها غلط‌اند، نه کد» ناقص بود. دقیق‌تر: **دو ایرادِ جدا، هر دو سمتِ تست/قرارداد، هیچ‌کدام خطای محاسبه نه.** (الف) تست و کد سرِ شکلِ خروجی توافق نداشتند
  (`{year,month,day}` در برابر `{gy,gm,gd}`) — ۷ از ۸ ردشده؛ مدل این را با بردنِ **کد** (و `app.js`) به شکلِ تست حل کرد، که درست است چون هیچ‌کدام خواستهٔ کاربر نبود. (ب) یک تست واقعاً غلط بود (فاصلهٔ
  ۱۴۰۳/۱۲/۲۹ تا ۱۴۰۴/۱/۱ را یک روز می‌خواست؛ در سالِ کبیسه دو روز است) — من در ورودیِ ۱ این را «دنبالهٔ همان ناسازگاری» خوانده بودم؛ نبود.
- **[FINDING]** (باز) موتور این نتیجه را **سبز اعلام نکرد**: حکم `works_tests_rewritten` («🟡 کار می‌کند … مدل ۳۵ تا از ۶۶ تستی را که قبول بود حذف/بازنویسی کرد»). علت: DeepSeek در دورِ ریشه‌یابی به‌جای اصلاحِ
  همان یک تست، **کلِ فایلِ تست را با نام‌های تازه** نوشت (۲۳ ⇒ ۳۱ مورد؛ ۲۲ نامِ قبول‌شده دیگر نیست). کیس‌های الزامیِ مالک در مجموعهٔ تازه هستند (۱۴۰۳/۱/۱، 2025-03-21، ۱۴۰۳/۱۲/۳۰، ۳۰ اسفندِ غیرکبیسه)،
  ولی «مرز سال میلادی 2024-12-31» و «رفت‌وبرگشت میلادی → شمسی → میلادی» دیگر تستِ جدا ندارند. قاعدهٔ «تستِ قبول‌شده با همان نام بماند» درست کار کرد و همین را گفت؛ ولی پذیرشِ مالک («npm test سبز»)
  به معنای لفظی برقرار است و به معنای حکمِ سبزِ موتور نه. عددِ «۳۵ از ۶۶» هم گمراه‌کننده است: خطِ پایه نام‌های هر دو مجموعه (قدیم و تازه‌ای که دورِ ۳ باز عوض کرد) را جمع زده.
- **[DECISION]** سقفِ زمانِ دورِ فوری پر شد ⇒ برگه `partial` (بندِ ۱ انجام و روی production دیده شد؛ بندِ ۲ به معنای «تست‌ها و سناریو درست» انجام، به معنای «✅ سبزِ موتور» نه). فایل‌های پروژه را دستی
  دست نزدم: نتیجه باید کارِ خودِ موتور باشد، وگرنه سنجشِ بندِ ۱ بی‌معنا می‌شود.
- **[TODO]** (دورِ بعدِ همین برگه) ۱) دورِ `root_cause` (و ترجیحاً هر دور) فقط **تست‌های ردشده** را عوض کند: نامِ تست‌های قبول‌شده صریح در پرامپت بیاید و نوشتنِ فایلِ تستی که نامِ قبول‌شده‌ای را حذف می‌کند
  قطعی رد/برگردانده شود (همان دور، بی‌هزینهٔ یک دورِ کامل)؛ ۲) حلقه پس از دوری که همهٔ تست‌ها و سناریو قبول‌اند و فقط «نامِ گم‌شده» مانده دورِ دیگری نزند (دورِ ۳ این‌جا فقط بدتر کرد)؛
  ۳) شمارِ `lost_passing`/`base_passing` فقط نسبت به آخرین مجموعهٔ پذیرفته‌شده؛ ۴) سپس همین پروژه تا «✅».

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-25 · یک اجرای واقعیِ selfcheck با DeepSeek روی production + `node --test` و فراخوانیِ مستقیمِ `shamsi.js` از zip ِ production + عکسِ صفحهٔ پروژه

## 2026-11-27 (۱) — ناظر، دورِ ۱۳: کارهای ماندهٔ PM-INS-0039 (وضعیتِ تجربه‌ها) + سنجشِ کاملِ دیوارِ ورود

- **[FINDING]** کارتابل خالی بود (بدهی ۰؛ برگه‌های ۳۷ تا ۴۱ را مالک تأیید کرده و بایگانی شده‌اند). برگهٔ ۳۹ با `partial` بسته و سپس بایگانی شد، ولی پنج `[TODO]` ِ آن (WORKLOG ۲۴-۱۱ (۵)) انجام نشده بود:
  کلِ کاتالوگِ production (۳۹۷ ورودی، همهٔ صفحه‌ها) هنوز unknown ۲۴ · partial ۱۷ (۸ تا «دوپهلو») · solved ۳۵۶ بود.
- **[DECISION]** چون برگه دیگر در صف برنمی‌گردد، همان TODOها را همین دور انجام دادم. متنِ ۲۴ فایل در مخزن‌های دیگر است و این نشست به آن‌ها دسترسی ندارد؛ قاعده‌ها را از روی `status_evidence` ِ ثبت‌شدهٔ همان ورودی‌ها
  (سرفصل‌ها و جملهٔ نقل‌شده) و نمونه‌های هم‌شکل نوشتم — محتاطانه: سرفصلِ عنوان (`#`) کلِ فایل را «راه‌حل» نمی‌کند، و جملهٔ صریحِ بی‌گیومهٔ «still open» همچنان `partial` می‌دهد.
- **[CHANGE]** `backend/app/services/knowledge_status.py`: ۱) زیرسرفصل‌های یک بخشِ راه‌حل (سطحِ ≥۲) جزوِ همان بخش شمرده می‌شوند؛ ۲) سرفصلِ «Rule / Rules / The rules» شاهدِ درسِ قابلِ‌اعمال؛ ۳) متنِ داخلِ «…»، "…"، “…” و `…`
  (تا ۸۰ نویسه، یک خط) پیش از جست‌وجوی نشانهٔ ناتمامی کنار می‌رود، «or still open» شمارشِ حالت است نه ادعا، و `still open\b` دیگر «still opened» را نمی‌گیرد؛ ۴) `RULES_VERSION = 2` و `status_stamp()`.
  `backend/app/services/knowledge_center_service.py`: مدلِ ارزان علاوه بر «دوپهلو» برای فایلِ بی‌شاهدِ دارای متن (≥۳۰۰ نویسه) هم پرسیده می‌شود (همان سقفِ ۶۰ در هر سینک)؛ اگر مدل جواب نداد/بی‌قالب بود/سقف پر شد، دلیل به
  انتهای `status_evidence` می‌آید؛ `status_checked_hash` حالا `هش@r2` است ⇒ سینکِ بعدی همهٔ ورودی‌ها را **یک‌بار** دوباره می‌خواند (بی‌حذف، بی‌تغییرِ `updated_at` و بی‌پردازشِ گرانِ دوباره).
- **[VERIFY]** `backend/tests/test_knowledge_status.py` ۲۸ قبول (۱۱ تستِ تازه: زیرسرفصل، عنوانِ سطحِ ۱، Rule، چهار جملهٔ کاذبِ واقعیِ production، نامِ ابزار در سرفصل، جملهٔ بازِ واقعی، مسیرِ مدل با/بی‌پاسخ، بازخوانیِ یک‌باره با
  عوض‌شدنِ قاعده). ۹ تجربهٔ همین مخزن با قاعدهٔ تازه همان `solved` ِ قبلی را می‌گیرند. گیتِ کامل در `scripts/ship.sh`.
- **[VERIFY]** دیوارِ ورود روی production: هر ۳۸۲ مسیرِ GET ِ `inventory.json` بی‌هدر ⇒ ۳۷۸ × ۴۰۱ و ۴ × ۲۰۰ (`/`، `/health`، `/api/auth/config`، `/api/inspector-agent/login/import` — همه در `PUBLIC`). مسیرهای غیرِ GET سنجیده نشد.
- **[VERIFY]** اسکنِ سطح: production ۱۶ صفحه / ۳۶ نما / ۰ خطا؛ محلی ۱۵ / ۳۳ / ۰. درایو وصل، spool ۰. دیسک ۶۹٫۸٪؛ `database.db` ۵۰۸ مگابایت (سه روز پیش ۴۸۵).
- **[TODO]** شمارِ production پس از دیپلوی و سینکِ خودکار (unknown و partial ِ «دوپهلو») در دورِ بعد ثبت شود؛ اگر مدل برای فایل‌های بی‌شاهد جواب نداد، دلیلش حالا در شاهدِ همان ورودی است.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-27 · pytest و بیلدِ کامل + ۳۸۲ درخواستِ بی‌ورود و اسکنِ ۳۶ نما روی production + شمارِ کاملِ کاتالوگِ production پیش از تغییر

## 2026-11-27 (۲) — اصلاح: نمونهٔ دیسکِ کانتینرِ ناظر از `backend/storage/disk_history.json` برگشت

- **[CORRECTION]** کامیتِ `e5d85e1` ناخواسته یک نمونهٔ «تاریخچهٔ دیسک» را که سرورِ **محلیِ** ناظر (برای اسکنِ سطح) نوشته بود با خود برد (`git add -A` در `ship.sh`). این فایل از کامیتِ `2659190` ردیابی می‌شود و عددهایش
  مالِ کانتینر است نه production. محتوای قبلی برگردانده شد؛ چیزی حذف نشد.
- **[TODO]** این فایل دادهٔ زمانِ اجراست و جایش در git نیست (مثلِ بقیهٔ `backend/storage/oversight/*` در `.gitignore`)؛ برداشتنش از ردیابی تصمیمِ مالک است — تا آن وقت هر اجرای محلیِ سرور آن را تغییر می‌دهد.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-27 · `git diff 7bceb83 -- backend/storage/disk_history.json` خالی است

## 2026-11-27 (۳) — PM-INS-0039 (ادامه): پذیرشِ production ِ قاعدهٔ نسخهٔ ۲، و چرا مدل برای نیمی از فایل‌ها حکم نداد

- **[VERIFY]** پس از دیپلویِ `eef2c09` سینکِ خودکار همهٔ ۳۹۷ ورودی را یک‌بار دوباره خواند (`reclassified = 17`، ۰ حذف، ۰ ورودیِ تازه). کلِ کاتالوگِ production (همهٔ ۲۰ صفحه):
  **پیش** solved ۳۵۶ · unknown ۲۴ · partial ۱۷ ⇒ **پس** solved ۳۶۷ · partial ۱۵ · unknown ۱۲ · open ۳. هیچ ورودیِ `solved` بدتر نشد.
  جزئیات: `a-status-that-cannot-lie` ⇒ solved (راه‌حل زیرِ زیرسرفصل‌ها، ۱۲۴۶ نویسه)؛ سه فایلِ «Problem / Rule» ⇒ solved؛ پنج «partial» ِ کاذب (نقل‌قولِ «still open/still broken»، «or still open»، «still opened»، نامِ ابزارِ
  «تکمیلِ ناتمام‌ها») ⇒ solved؛ از فایل‌های بی‌شاهد مدل ۲ تا را solved، ۳ تا را partial و ۳ تا را open داد — با دلیلِ یک‌جمله‌ای روی کارت (مثلاً «علت ثبت شده ولی هیچ رفعِ اعمال‌شده‌ای نیست»).
- **[FINDING]** پاسخِ پرسشِ بازِ ۲۴-۱۱ («چرا مدل بی‌پاسخ ماند — سنجیده نشد»): در ۱۱ از ۲۲ پرسش، شاهدِ تازه می‌گوید «پاسخِ مدل قالبِ STATUS نداشت» — یعنی مدل **بود و جواب داد**، ولی خطِ حکم نرسید. سقفِ پاسخ ۱۲۰ توکن بود؛
  مدلی که پیش از جواب فکر می‌کند همان را خرج می‌کند. (متنِ خودِ پاسخ‌ها ثبت نشده بود، پس این محتمل‌ترین علت است نه اثبات‌شده.)
- **[CHANGE]** `knowledge_center_service.py`: سقفِ پاسخ ۱۲۰ ⇒ ۶۰۰ توکن (`MODEL_STATUS_MAX_TOKENS`)؛ پاسخِ بی‌قالب حالا با نامِ مدل و ۹۰ نویسهٔ اولش در `status_evidence` می‌آید (و «پاسخِ خالی» جدا گفته می‌شود).
  `knowledge_status.py`: پاسخی که با خودِ واژهٔ وضعیت **شروع** می‌شود هم پذیرفته است («solved — …»)؛ واژهٔ وضعیت وسطِ جمله («this is not solved») همچنان حکم نیست. `RULES_VERSION = 3` ⇒ یک بازخوانیِ دیگر.
- **[VERIFY]** `test_knowledge_status.py` ۳۰ قبول (۲ تستِ تازه). شمارِ production پس از این دیپلوی در گزارشِ دور (`docs/supervisor/RUNLOG.md`، اجرای ۱۳).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-27 · مقایسهٔ ورودی‌به‌ورودیِ کلِ کاتالوگِ production پیش و پس از سینک (۳۹۷ ورودی، ۰ حذف) + pytest

## 2026-11-27 (۴) — PM-INS-0039: شمارِ نهاییِ production پس از قاعدهٔ ۳ — «نامشخص» ۲۴ ⇒ ۲

- **[VERIFY]** پس از دیپلویِ `17ee0e6` سینکِ خودکار دوباره همهٔ ۳۹۷ ورودی را خواند (`reclassified = 10`، ۰ حذف). کلِ کاتالوگِ production: **solved ۳۶۸ · partial ۲۳ · open ۳ · regressed ۱ · unknown ۲**
  (آغازِ دور: ۳۵۶ · ۱۷ · ۰ · ۰ · ۲۴). با سقفِ ۶۰۰ توکن مدل به هر ۱۲ پرسشِ ماندهٔ قبلی در قالب جواب داد؛ دو «دوپهلو»ی مانده هم حکمِ مدل گرفتند. منبعِ حکم‌ها: متن ۳۱۹ · سرآیند ۵۲ · بلوکِ Resolution ۳ · مدل ۲۱ · بی‌شاهد ۲.
- **[FINDING]** ۲ «unknown» ِ مانده (`a-native-confirm-is-not-a-delete-guard`، `static-export-links-need-the-trailing-slash` در ALLIN1) بی‌سرفصل و کوتاه‌تر از ۳۰۰ نویسه‌اند؛ عمداً به مدل داده نمی‌شوند.
- **[FINDING]** ۲۱ حکمِ مدل را با خواندنِ خودِ فایل‌ها **نسنجیدم** (مخزن‌های دیگر). مدل سخت‌گیر است: ۱۴ «نیمه‌حل» بیشتر به این دلیل که «متن نمی‌گوید اصلاح اعمال و آزموده شد» — برای دستیار این طرفِ امن است
  (درسِ نیمه‌حل را راه‌حلِ قطعی معرفی نمی‌کند). هر حکم دلیلش را روی کارت دارد و با `resolution_status` در سرآیندِ فایل قابلِ‌اصلاح است.
- **[CHANGE]** فقط مستندات: `docs/supervisor/{RUNLOG.md,OPEN_ITEMS.md,runs.jsonl}` (موردِ بازِ #۷: `backend/storage/disk_history.json` ردیابی‌شده در git).

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-11-27 · مقایسهٔ ورودی‌به‌ورودیِ کلِ کاتالوگِ production پس از سینکِ دوم (۳۹۷ ورودی، ۰ حذف)

## 2026-12-01 (۱) — ناظر، دورِ ۱۴: دورِ بی‌تغییر — گیتِ سبز، اسکنِ production تمیز، کارتابل بی‌بدهی

- **[VERIFY]** کارتابل: بدهی ۰، فوری ۰، ۵ برگه منتظرِ مالک (۱۲، ۳۱، ۳۳، ۳۵، ۳۶). pytest ۱۰۲۹ قبول / ۷ skip؛ `npm run build` سبز. اسکنِ سطحِ production: ۱۶ صفحه / ۳۶ نما / ۰ خطا. inventory بی‌کاهش (۸۰۲ مسیر API).
- **[VERIFY]** مرکز دانش (کلِ ۴۰۳ ورودی): solved ۳۷۳ · partial ۲۴ · open ۳ · regressed ۱ · unknown ۲ — شش ورودیِ تازه هیچ‌کدام «unknown» نشد.
- **[FINDING]** دیسک ۷۰٫۳٪؛ `tasks.json` ۱۳۹ ⇒ ۱۴۷ مگابایت در چهار روز و سرایدار چیزی آزاد نمی‌کند (OPEN_ITEMS #۶، تصمیمِ مالک).
- **[CHANGE]** فقط مستندات: `docs/supervisor/{RUNLOG.md,OPEN_ITEMS.md,runs.jsonl,INVENTORY.md,inventory.json,last_surface_scan.json}`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-01 · اجرای کاملِ گیت + اسکنِ مرورگریِ production + شمارشِ کلِ کاتالوگ

## 2026-12-08 (۱) — ناظر، دورِ ۱۵: دورِ بی‌تغییر — گیتِ سبز، اسکنِ production تمیز، کارتابل بی‌بدهی

- **[VERIFY]** `pytest` ۱۰۲۹ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ اسکنِ production ۱۶ صفحه / ۳۶ نما / ۰ شکست؛ inventory بی‌کاهش (۸۰۲ مسیر، ۱۱۲ سرویس).
- **[VERIFY]** کارتابل: بدهی ۰، صفِ فوری خالی، ۵ برگه منتظرِ مالک (۱۲، ۳۱، ۳۳، ۳۵، ۳۶). درایو وصل، spool ۰.
- **[FINDING]** دیسک ۷۱٫۱٪؛ `tasks.json` ۱۴۷ ⇒ ۱۵۳ مگابایت در هفت روز و سرایدار چیزی آزاد نمی‌کند (OPEN_ITEMS #۶، تصمیمِ مالک).
- **[CHANGE]** فقط مستندات: `docs/supervisor/{RUNLOG.md,OPEN_ITEMS.md,runs.jsonl,INVENTORY.md,inventory.json}`، `docs/handbook/PROGRESS.md`.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-08 · اجرای کاملِ گیت + اسکنِ مرورگریِ production

## 2026-12-13 (۱) — اسکنِ خودکارِ اتاق فرمان موقتاً خاموش + اسکنِ گیرکرده قرنطینه شد (چرخهٔ مرگِ ۷۶دقیقه‌ای بک‌اند)

- **[OWNER]** مالک (۲۰۲۶-۱۲-۱۳): «اسکن oversight را موقتاً خاموش و اسکن گیرکرده را قرنطینه کن» — پس از تشخیصِ زیر.
- **[FINDING]** `ai-creator-backend` روی Render (standard، فرانکفورت، ۱ نمونه) ماه‌هاست در چرخهٔ ~۷۶دقیقه‌ای می‌میرد: ~۶۰ دقیقه پس از بالا آمدن اسکنِ عمیقِ زمان‌بندی‌شده شروع می‌شود، ~۱۴ دقیقه بعد فرآیند ساکت می‌شود (health تایم‌اوت، ~۸۰ ثانیه قطعی)، Render نمونه را restart می‌کند و بازیابیِ اسکنِ قطع‌شده (`mark_interrupted_scans`) تلاشِ بعدی را ~۱ ساعت بعد رزرو می‌کرد — همان رزرو چرخه را زنده نگه می‌داشت. امروز تا ۱۱:۵۱ دبی ۷ بار، روزهای اخیر ~۱۸–۲۰ بار در روز، از فوریه ۵۴۴ رویداد `server_failed`. آخرین دیپلوی پیش از این اصلاح ۸ دسامبر بود. علتِ محتمل: پرشدنِ حافظه یا قفلِ event loop در اسکن؛ عددِ دقیقِ حافظه/CPU و لاگِ OOM در دسترس نبود (ثابت‌نشده).
- **[CHANGE]** `oversight_deep_scan_service.py`: پرچمِ تازهٔ `auto_scan_enabled()` — اسکنِ **زمان‌بندی‌شده** پیش‌فرض خاموش است (`OVERSIGHT_AUTO_SCAN_ENABLED` ست نشده ⇒ خاموش)؛ اسکنِ دستی از UI/API سر جایش است. `mark_interrupted_scans()` دیگر retry یک‌ساعته رزرو نمی‌کند: اسکنِ کشته‌شده (و رکوردِ قدیمیِ `interrupted` ِ اسکنِ گیرکرده، یک‌بار) با وضعیتِ تازهٔ `quarantined` + دلیل + شمارشِ قطع‌شدن‌ها (`interrupted_count`) قرنطینه می‌شود (رکورد حذف نمی‌شود)، و نوبتِ بعدیِ پروژه به آهنگِ عادیِ خودش برمی‌گردد (`last_scan_at=now`، `next_scan_at=now+scan_interval_hours`) تا حتی با روشن‌کردنِ دوبارهٔ پرچم، اسکنِ فوریِ تکراری رخ ندهد. `oversight_service.py`: بخشِ اسکنِ `scheduler_tick` و خودِ `_scheduled_scan` با همان پرچم گیت شدند؛ شروعِ حلقهٔ زمان‌بند وضعیتِ پرچم و شمارِ قرنطینه‌ها را لاگ می‌کند.
- **[VERIFY]** تستِ تازهٔ `backend/tests/test_oversight_auto_scan_quarantine.py` (پرچم پیش‌فرض خاموش و روشن‌شدن با env؛ قرنطینه بی‌حذف و بی‌رزروِ یک‌ساعته و idempotent؛ گیتِ زمان‌بند) + به‌روزرسانیِ تستِ ممیزیِ ۱۵-۱۱ به وضعیتِ تازه — ۵ قبول. دیپلویِ production زنده شد و لاگِ شروع «scheduled auto-scan is OFF» را ثبت کرد؛ health ِ ۲۰۰ سریع.
- **[TODO]** روشن‌کردنِ دوباره فقط وقتی: اسکن تکه‌تکه و در worker جدا اجرا شود و مصرفِ حافظه/CPU هنگامِ اسکن ثبت شود؛ آن‌وقت `OVERSIGHT_AUTO_SCAN_ENABLED=1` روی Render (بدون دیپلوی). ارتقای پلن به‌تنهایی راه‌حل نیست (اگر نشتِ حافظه باشد فقط مرگ را عقب می‌اندازد). اسکنِ قرنطینه‌شده با اجرای دستی از اتاق فرمان قابلِ اجراست و رکوردش در `scan_progress` می‌ماند.

> **امضا:** `Muse (Muse Spark)` · 2026-12-13 · pytest (۵ تستِ نگهبانِ قرنطینه/پرچم) + بررسیِ لاگ و health ِ production پس از دیپلوی

## 2026-12-15 (۱) — ناظر، دورِ ۱۶: اصلاحِ چرخهٔ مرگ روی production تأیید شد + ناظر حالا تاریخچهٔ restart را می‌خواند

- **[VERIFY]** اصلاحِ ۱۳-۱۲ (`02f64ce`/`7bfaf2e`) روی production: رویدادهای Render ِ `ai-creator-backend` ⇒ **۰ `server_failed` پس از دیپلوی ِ ۱۳-۱۲ ۰۸:۱۲Z** (~۴۰ ساعت تا این دور)؛ پیش از آن ۱۰۰ بار در ۷ روز و ۴۴۷ بار در ۳۰ روز، همه «health check timed out»، با فاصلهٔ میانهٔ ۷۷ دقیقه. اسکنِ گیرکرده (`44aa6743…`) با `status: quarantined`، `interrupted_count: 1` و نوبتِ بعدی ۲۰-۱۲ دیده شد؛ ۵ پروژه نوبتِ گذشته دارند ولی اسکنِ زمان‌بندی‌شده اجرا نشده ⇒ پرچم واقعاً خاموش است. فرانت: ۰ شکست در ۷ روز.
- **[FINDING]** (خودِ ناظر، بالا) پانزده دورِ ناظر با یک `/health` در لحظه «healthy» نوشتند در حالی که سرویس از فوریه هر ~۷۶ دقیقه می‌مرد — قطعیِ ~۱۰۰ثانیه‌ای را نمونه‌گیریِ تکی نمی‌بیند.
- **[FINDING]** (کم، پیامدِ تصمیمِ مالک) تا روشن‌شدنِ دوبارهٔ `OVERSIGHT_AUTO_SCAN_ENABLED`، هیچ‌یک از ۹ پروژهٔ تحتِ نظر اسکنِ دوره‌ای نمی‌گیرد (فقط دستی) ⇒ OPEN_ITEMS #۸.
- **[CHANGE]** `scripts/supervisor/restarts.py` (تازه، فقط‌خواندنی): شمارِ `server_failed`، فاصلهٔ میانه، دلیل‌ها و شمارِ پس از آخرین دیپلوی از `/services/{id}/events` ِ Render با صفحه‌بندی؛ خروج ۴ = شکست پس از آخرین دیپلوی، ۳ = نتوانستم بخوانم. `docs/supervisor/PROMPT.md` ⇒ **v4** (v3 در `archive/PROMPT-v3-2026-12-15.md`): بندِ ۲-ج اول تاریخچه را می‌خواهد. درس: `experiences/snapshot-health-misses-crash-loop.md`. HANDBOOK بخشِ ۳ و PROGRESS. کدِ محصول دست نخورد.
- **[VERIFY]** pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ `restarts.py --days 7` ⇒ خروج ۰ (۰ پس از دیپلوی)، `--days 30` ⇒ ۴۴۷ شکستِ پیش از اصلاح.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-15 · خواندنِ رویدادهای Render (۷ و ۳۰ روز) + وضعیتِ اسکن‌های production + گیتِ کامل

## 2026-12-18 (۱) — ناظر، دورِ ۱۷: فرانت‌اند ِ production به دستِ مالک معلق است + `restarts.py` تعلیق را می‌بیند

- **[FINDING]** (بالا، اقدامِ مالک) `ai-creator-frontend` از ۲۰۲۶-۱۲-۱۷ ۰۴:۴۹Z معلق است (رویدادِ Render ‏`suspender_added`، actor = User)؛ هر صفحه ۵۰۳ «Service Suspended». بک‌اند سالم. ناظر از سر نگرفت — تصمیمِ مالک است ⇒ OPEN_ITEMS #۹.
- **[FINDING]** (خودِ ناظر، متوسط) `restarts.py --service frontend` برای سرویسِ معلق `ok`/خروج ۰ می‌داد: سرویسِ معلق `server_failed` ندارد و «بی‌شکست» با «سالم» یکی گرفته می‌شد.
- **[CHANGE]** `scripts/supervisor/restarts.py`: خواندنِ `GET /services/{id}` (فقط‌خواندنی) ⇒ `suspended`، `suspenders`، `suspended_since`؛ **خروج ۵** = سرویس معلق است (گزارش کن، خودت از سر نگیر).
- **[VERIFY]** فرانت ⇒ خروج ۵ با `suspended_since` ۱۷-۱۲؛ بک‌اند ⇒ خروج ۰ (۴۵ شکست در ۷ روز، همه پیش از ۱۳-۱۲ ۰۷:۵۰Z ⇒ اصلاحِ چرخهٔ مرگ ~۴٫۷ روز پایدار). pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ inventory بدونِ کاهش؛ دیسک ۷۰٫۴٪، `tasks.json` بی‌رشد.
- **[REVERT]** `git revert` همین کامیت (فقط اسکریپتِ ناظر و مستندات).
- **[TODO]** مالک: تعلیقِ فرانت عمدی است؟ وگرنه «Resume Service» در Render.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-18 · خواندنِ رویدادها و وضعیتِ سرویس‌های Render + سه درخواستِ فرانت + گیتِ کامل

## 2026-12-22 (۱) — ناظر، دورِ ۱۸: دورِ بی‌تغییرِ کد — فرانت هنوز معلق؛ دیپلوی ِ ۵۱۲ مگابایتی ِ بک‌اند OOM شد

- **[VERIFY]** بک‌اند: ۰ `server_failed` در ۷ روز (`restarts.py` خروج ۰)، `/health` healthy. فرانت: `restarts.py` خروج ۵ (معلق از ۱۷-۱۲ به دستِ مالک)، `GET /` ⇒ ۵۰۳. pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ inventory بدونِ کاهش؛ درایو وصل، spool ۰؛ دیسک ۷۰٫۶٪؛ دیوارِ ورود (نمونهٔ ۴ مسیر) ۴۰۱.
- **[FINDING]** (کم، اطلاعاتی) رویدادهای Render: ۱۹-۱۲ ۱۷:۴۰Z تغییرِ پلن توسطِ مالک ⇒ دیپلوی با `oomKilled` (سقفِ 512Mi) شکست خورد؛ تغییرِ دوباره ⇒ پلنِ کنونیِ `1c-2g` موفق. بک‌اند روی ۵۱۲ مگابایت بالا نمی‌آید.
- **[CHANGE]** فقط مستندات: RUNLOG دورِ ۱۸، runs.jsonl، OPEN_ITEMS (#۹ و #۶ به‌روز)، INVENTORY. کدِ محصول دست نخورد.
- **[REVERT]** `git revert` همین کامیت (فقط مستندات).
- **[TODO]** مالک: تعلیقِ فرانت عمدی است؟ وگرنه «Resume Service» در Render.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-22 · خواندنِ رویدادها و وضعیتِ سرویس‌های Render + کارتابل + گیتِ کامل

## 2026-12-25 (۱) — ناظر، دورِ ۱۹: فرانت هنوز معلق؛ `restarts.py` تاریخِ تعلیقِ قدیمی را گم نمی‌کند

- **[FINDING]** (خودِ ناظر، کم) تعلیقِ فرانت (۱۷-۱۲) اکنون از پنجرهٔ ۷ روزه بیرون افتاده و `restarts.py --service frontend` با `suspended_since: null` گزارش می‌داد (خروج ۵ درست بود، ولی «از کی» گم شد).
- **[CHANGE]** `scripts/supervisor/restarts.py`: اگر سرویس معلق است و رویدادِ `service_suspended` در پنجره نیست، رویدادها را تا ۳۶۵ روز عقب (فقط‌خواندنی) می‌خواند. کدِ محصول دست نخورد.
- **[VERIFY]** فرانت ⇒ خروج ۵، `suspended_since` ۲۰۲۶-۱۲-۱۷T04:49:30Z، `GET /` ⇒ ۵۰۳. بک‌اند ⇒ ۰ `server_failed` در ۷ روز (خروج ۰)، `/health` healthy. pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ inventory بدونِ کاهش؛ درایو وصل، spool ۰؛ دیسک ۷۰٫۵٪؛ دیوارِ ورود (نمونهٔ ۴ مسیر) ۴۰۱.
- **[REVERT]** `git revert` همین کامیت (اسکریپتِ ناظر و مستندات).
- **[TODO]** مالک: تعلیقِ فرانت عمدی است؟ وگرنه «Resume Service» در Render.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-25 · خواندنِ رویدادها و وضعیتِ سرویس‌های Render + کارتابل + گیتِ کامل

## 2026-12-29 (۱) — ناظر، دورِ ۲۰: بک‌اند ِ production هم به دستِ مالک معلق شد — کارتابل در دسترس نیست

- **[FINDING]** (بالا، اطلاعاتی) `inspection.py whoami` ⇒ HTTP 503 «Service Suspended». `restarts.py` ⇒ بک‌اند خروج ۵، معلق از ۲۰۲۶-۱۲-۲۵ ۲۲:۲۷Z به دستِ حسابِ مالک؛ فرانت همچنان معلق از ۱۷-۱۲. هر دو سرویسِ production خاموش‌اند.
- **[DECISION]** سرویس از سر گرفته نشد (اقدامِ عمدیِ مالک؛ برگشت‌پذیرترین انتخاب = دست نزدن). کارتابل و سنجه‌های production «نسنجیدم» ثبت شد، نه صفر.
- **[CHANGE]** فقط مستندات: RUNLOG دورِ ۲۰، runs.jsonl، OPEN_ITEMS (#۱۰ تازه، #۹ به‌روز)، INVENTORY، PROGRESS. کدِ محصول دست نخورد.
- **[VERIFY]** pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ inventory (محلی) بدونِ کاهش؛ `GET /health` ⇒ ۵۰۳.
- **[REVERT]** `git revert` همین کامیت (فقط مستندات).
- **[TODO]** مالک: تعلیقِ بک‌اند و فرانت عمدی است؟ وگرنه «Resume Service» در Render.

> **امضا:** `Claude Code (Anthropic CLI)` · 2026-12-29 · خواندنِ وضعیت و رویدادهای سرویس‌های Render + گیتِ کامل

## 2027-01-01 (۱) — ناظر، دورِ ۲۱: بک‌اند و فرانتِ production هنوز به دستِ مالک معلق‌اند — کارتابل در دسترس نیست

- **[FINDING]** (اطلاعاتی، تکرارِ دورِ ۲۰) `inspection.py whoami` ⇒ HTTP 503 «Service Suspended». `restarts.py` ⇒ بک‌اند خروج ۵ (معلق از ۲۰۲۶-۱۲-۲۵ ۲۲:۲۷Z)، فرانت خروج ۵ (معلق از ۲۰۲۶-۱۲-۱۷ ۰۴:۴۹Z).
- **[DECISION]** سرویس از سر گرفته نشد (اقدامِ عمدیِ مالک؛ برگشت‌پذیرترین انتخاب = دست نزدن). سنجه‌های production «نسنجیدم» ثبت شد، نه صفر.
- **[CHANGE]** فقط مستندات: RUNLOG دورِ ۲۱، runs.jsonl، OPEN_ITEMS (#۹، #۱۰ به‌روز)، INVENTORY، PROGRESS. کدِ محصول دست نخورد.
- **[VERIFY]** pytest ۱۰۳۳ قبول / ۷ skip / ۰ شکست؛ `npm run build` سبز؛ inventory (محلی) بدونِ کاهش.
- **[REVERT]** `git revert` همین کامیت (فقط مستندات).
- **[TODO]** مالک: تعلیقِ بک‌اند و فرانت عمدی است؟ وگرنه «Resume Service» در Render.

> **امضا:** `Claude Code (Anthropic CLI)` · 2027-01-01 · خواندنِ وضعیت و رویدادهای سرویس‌های Render + گیتِ کامل

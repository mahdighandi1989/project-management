---
title: "A health snapshot misses a crash loop — read the platform's event history"
tags: ["monitoring", "health-check", "crash-loop", "render", "paas", "supervisor", "observability"]
topic_canonical: "snapshot-health-misses-crash-loop"
source:
  type: "claude-code-task"
  origin: "claude-code"
  imported_at: "2026-12-15T01:00:00Z"
created_at: "2026-12-15T01:00:00Z"
updated_at: "2026-12-15T01:00:00Z"
merged_from: []
---

# A health snapshot misses a crash loop

## 🎯 چالش / Challenge

یک ناظرِ خودکار هر چند روز یک‌بار `GET /health` را صدا می‌زد و «healthy» می‌گرفت. در همان ماه‌ها سرویس هر ~۷۶ دقیقه
می‌مرد: یک کارِ پس‌زمینهٔ زمان‌بندی‌شده (اسکنِ سنگین) فرآیند را ساکت می‌کرد، health check ِ سکو تایم‌اوت می‌داد، سکو
نمونه را restart می‌کرد، و منطقِ «بازیابیِ کارِ قطع‌شده» همان کار را یک ساعت بعد دوباره رزرو می‌کرد ⇒ چرخه. هر قطعی
فقط ~۱۰۰ ثانیه بود، پس احتمالِ اینکه یک نمونه‌گیریِ تکی درست در قطعی بیفتد ناچیز بود. صدها رویدادِ `server_failed`
در تاریخچهٔ خودِ سکو ثبت بود و هیچ‌کس نخواندش.

## 💡 راه‌حل / Solution

1. سلامت را از **تاریخچه** بسنج، نه لحظه: رویدادهای سکو (`/services/{id}/events` در Render، یا معادلش در هر PaaS)
   را در یک پنجره (مثلاً ۷ روز) بخوان و `server_failed`/restart را بشمار.
2. **فاصلهٔ میانه** بینِ شکست‌ها را حساب کن. فاصلهٔ ثابت (مثلاً ۷۵–۷۸ دقیقه) امضای یک چرخهٔ قطعی است — دنبالِ
   زمان‌بندیِ هم‌دوره در کد بگرد.
3. شکست‌های **پس از آخرین دیپلوی** را جدا بشمار: اصلاحی که با دیپلو آمده فقط با فاصلهٔ بی‌شکستِ بعد از آن تأیید می‌شود.
4. «نتوانستم بخوانم» (API در دسترس نبود) را با کدِ خروجِ جدا گزارش کن، نه «صفر شکست».

## 🧪 نمونه کد (Anonymized)

```python
fails = sorted(ts(e) for e in events if e["type"] == "server_failed")
gaps = [(b - a).total_seconds() / 60 for a, b in zip(fails, fails[1:])]
last_deploy = max(ts(e) for e in events if e["type"] == "deploy_ended")
after = [f for f in fails if f > last_deploy]
print(len(fails), statistics.median(gaps), len(after))
exit(4 if after else 0)
```

## ⚠️ نکات حیاتی / Pitfalls

- endpointِ رویدادها صفحه‌بندی دارد؛ با `cursor` تا آغازِ پنجره برو، وگرنه «۴۰ رویداد» را «کل» می‌خوانی.
- «بازیابیِ خودکار» ِ کارِ قطع‌شده اگر خودِ آن کار قاتل باشد، چرخه می‌سازد — کارِ کشته‌شده را قرنطینه کن، دوباره نزن.
- health check ِ سکو با تایم‌اوتِ کوتاه (۵ ثانیه) یعنی event loop ِ قفل‌شده هم «مرگ» است، حتی بدونِ OOM.

## 🔁 چطور در جای دیگر اعمال کنیم / How to Apply Elsewhere

- [ ] ناظر/مانیتورینگ علاوه بر health ِ لحظه، شمارِ restart در ۷ روزِ اخیر را از API ِ سکو بخواند.
- [ ] شمارِ restart پس از آخرین دیپلوی > ۰ ⇒ هشدار؛ فاصلهٔ ثابت ⇒ دنبالِ کرون/زمان‌بند با همان دوره.
- [ ] هر کارِ پس‌زمینه‌ای که پس از restart خودکار دوباره شروع می‌شود، سقفِ تلاش یا قرنطینه داشته باشد.

## 🔗 References
- مرتبط: `playwright-proxy-forces-loopback-through-proxy` (ابزارِ ناظر «نتوانستم ببینم» را «خراب است» گزارش نکند)

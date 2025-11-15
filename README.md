# بوت تعليم القرآن — Telegram Quran Learning Bot (MVP)

هذا المستودع يحتوي على نسخة MVP لبوت تيليغرام لتعليم القرآن الكريم: إكمال آيات، تتبع الحفظ، قواعد تجويد بسيطة، نصائح حفظية مجدولة، وتشغيل ملفات صوتية محليًا.

## ما يحتويه الـMVP
- بوت تيليغرام مبني على `aiogram`.
- API صغيرة بـ `FastAPI` لتشغيل البوت والخدمات.
- نص قرآني (عينة) بصيغة JSON في `app/data/tanzil.json`.
- سكربت لاستيراد نص Tanzil (`scripts/import_tanzil.py`).
- قواعد تجويد بسيطة وملف نصائح حفظية (50 نصيحة).
- دعم تشغيل محلي عبر Docker و docker-compose.
- اختبارات بسيطة باستخدام pytest.

## المتطلبات لتشغيل محليًا
1. Python 3.11+
2. Git
3. Docker (اختياري لتشغيل داخل حاوية)

## تشغيل سريع (بدون Docker)
1. انسخ `.env.example` إلى `.env` وعبّأ المتغير `TELEGRAM_BOT_TOKEN`.
2. ثبّت الاعتمادات:
   ```
   pip install -r requirements.txt
   ```
3. ضع ملف `tanzil.xml` في `data/` إذا رغبت باستيراد نص كامل، ثم:
   ```
   python scripts/import_tanzil.py
   ```
   أو استخدم العينة المرفقة في `app/data/tanzil.json`.
4. شغّل التطبيق:
   ```
   uvicorn app.api.main:app --reload
   ```
5. افتح تيليغرام وتفاعل مع البوت (ستستخدم البوت بنمط polling في MVP).

## تشغيل عبر Docker
```
cp .env.example .env
# عدّل .env بالقيم المناسبة ثم:
docker compose up --build
```

## ملفات مهمة
- `app/api/main.py` — نقطة الدخول لـFastAPI وتشغيل البوت في الخلفية.
- `app/bot/handlers.py` — معالجات أوامر البوت.
- `app/services/quran_service.py` — خدمة البحث/الإكمال على النص.
- `scripts/import_tanzil.py` — سكربت تحويل XML -> JSON (نمطي).
- `app/data/tanzil.json` — عينة نصية (مرفق).
- `app/data/tips.json` — 50 نصيحة حفظية جاهزة.

## ملاحظات شرعية وأخلاقية
- لا يتم تعديل نصوص الآيات في أي حال.
- لا يُجمع أو يُخزن أي بيانات حساسة دون موافقة صريحة.

لمزيد من التفاصيل، راجع README التفصيلي داخل المستودع أو اطلب مني رفع نسخة كاملة على GitHub.

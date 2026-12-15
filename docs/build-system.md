# البناء والتحقق

## المتطلبات

- Python 3.
- الحزم المحددة في `requirements.txt`: `markdown-it-py` و`Pygments`.
- Node.js حديث يدعم ES Modules و`node:test` لتشغيل اختبارات JavaScript.

## إعداد البيئة

Windows PowerShell:

```powershell
py -3 -m pip install -r requirements.txt
```

Linux / macOS:

```bash
python3 -m pip install -r requirements.txt
```

## أوامر العمل

```bash
python3 tools/build.py
npm test
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m http.server 8000
```

على Windows يمكن استخدام `py -3` بدلاً من `python3`.

## ما الذي يتحقق منه البناء؟

1. وجود ملف البيانات المولّدة وجدول البطاقات وخريطة الفصول.
2. استخراج البطاقات من `content/source/sections/` ومقارنتها مع `tools/typed/cards.json`.
3. تحويل ملفات `content/typed/` وفق مخطط الحقول وترتيب الأقسام.
4. التحقق من عدد الأقسام وخريطة توجيه الفصول القديمة.
5. إعادة كتابة `data/generated/book.js`.

للتأكد من أن البيانات الملتزم بها محدثة بعد البناء:

```bash
git diff --exit-code -- data/generated/book.js
```

الاختبارات لا تحتاج إلى `node_modules` أو اتصال بخدمة API. يتطلب بناء البيانات تثبيت متطلبات Python.

# Windows Black Book

قارئ كتاب تقني رقمي تفاعلي باللغة العربية لنظامي Windows 10 وWindows 11. يعتمد الموقع على Vanilla JavaScript ES Modules وCSS، ولا يحتاج إلى إطار واجهات أو خادم API.

## تشغيل الموقع

يتطلب الموقع خادم HTTP محلياً لأن التطبيق يستخدم ES Modules؛ فتح `index.html` مباشرة عبر `file://` غير مدعوم.

**Windows PowerShell:**
```powershell
py -3 -m http.server 8000
```

**Linux / macOS:**
```bash
python3 -m http.server 8000
```

ثم افتح http://localhost:8000.

## تعديل المحتوى

المحتوى موزع على ملفات Markdown داخل `content/source/sections/`، وليس في ملف واحد. كل ملف يمثل جزءاً من المصدر المقسّم، وتُستخدم معه بيانات المراجعة في `tools/typed/cards.json`. أما بطاقات العرض التي يقرأها الموقع فتوجد في `content/typed/`، ويحدد ترتيب الأقسام وبياناتها `content/typed/sections.json`.

**لا تعدّل `data/generated/book.js` يدوياً**؛ إنه ملف مولّد.

بعد تعديل المصدر أو البطاقات، أعد البناء:

```powershell
py -3 -m pip install -r requirements.txt
py -3 tools/build.py
```

```bash
python3 -m pip install -r requirements.txt
python3 tools/build.py
```

يفشل البناء عند اكتشاف اختلاف بين ملفات المصدر وجدول البطاقات المراجع أو عند وجود خلل في خريطة الفصول.

## الاختبارات

يتطلب اختبار JavaScript إصدار Node.js حديثاً يدعم ES Modules وNode Test Runner، كما تتطلب اختبارات Python تثبيت متطلبات البناء.

```powershell
npm test
py -3 -m unittest discover -s tests -p "test_*.py"
```

```bash
npm test
python3 -m unittest discover -s tests -p 'test_*.py'
```

لإعادة توليد البيانات والتحقق من عدم وجود اختلاف غير ملتزم به:

```bash
python3 tools/build.py
git diff --exit-code -- data/generated/book.js
```

## بنية المشروع

```text
.
├── index.html
├── assets/fonts/             # الخطوط المحلية
├── content/
│   ├── source/sections/      # المصدر المقسّم للكتاب
│   └── typed/                # بطاقات العرض والأقسام النوعية
├── data/generated/book.js   # بيانات الموقع المولّدة
├── docs/                     # التوثيق الفني
├── src/
│   ├── app/                  # تهيئة التطبيق والتوجيه والحالة
│   ├── components/           # المكونات المشتركة
│   ├── features/             # البحث والتنقل والقراءة والنسخ
│   ├── services/             # البيانات والتخزين المحلي
│   ├── types/                # مخطط بيانات الكتاب
│   └── utils/                # أدوات DOM والنصوص واتجاه الكتابة
├── styles/                   # طبقات CSS
├── tests/                    # اختبارات JavaScript وPython
└── tools/
    ├── builders/             # بناء بيانات القارئ
    └── typed/                # تحويل المصدر والتدقيق والخرائط
```

## ملاحظات مهمة

- البيانات المولّدة جزء من المستودع، ولذلك يمكن تشغيل القارئ دون تنفيذ أدوات البناء.
- لا يحتاج القارئ إلى `node_modules` أو اتصال بخدمة API.
- لا تنفّذ أوامر Windows قبل فهم أثرها ومتطلبات صلاحياتها ومخاطرها وطريقة التراجع عنها.
- وجود بطاقة أمر أو تصنيف خطر داخل الكتاب لا يغني عن التحقق من التوافق مع إصدار Windows وبيئة الجهاز المستهدف.

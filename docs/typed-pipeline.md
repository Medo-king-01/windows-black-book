# خط إنتاج الأقسام النوعية

يستخدم المشروع مصدرين متكاملين: ملفات المصدر النصي المقسّمة في `content/source/sections/`، وملفات البطاقات المنسقة للقراءة في `content/typed/`. لا يوجد ملف مصدر وحيد باسم `Windows_Black_Book.md` في البنية الحالية.

## السلسلة

```text
content/source/sections/*.md
        │
        ├── tools/builders/typed_from_files.py
        │       └── استخراج المداخل والحقول من ملفات المصدر
        │
        └── tools/typed/cards.json
                └── جدول البطاقات المراجع للمقارنة واكتشاف الانحراف
                         
content/typed/*.md + content/typed/sections.json
        │
        └── tools/builders/typed_cards.py
                └── تحويل البطاقات إلى HTML وبيانات الأقسام
                         
tools/typed/chapter-map.json
        │
        └── tools/builders/build_merged.py
                └── التحقق وتجميع بيانات الكتاب
                         
data/generated/book.js
        │
        └── index.html + src/
                └── واجهة القارئ التفاعلية
```

## أوامر التشغيل

```bash
python3 -m pip install -r requirements.txt
python3 tools/build.py
npm test
python3 -m unittest discover -s tests -p 'test_*.py'
```

على Windows يمكن استخدام `py -3` بدلاً من `python3`.

## مخطط البطاقة

تبدأ البطاقة بحقل «ببساطة» وهو شرح تحريري خاص بهذه النسخة، ثم الحقول التسعة:

`القسم` · `نسخة ويندوز` · `مستوى الخطر` · `المتطلبات` · `الخطوات` · `الأمر أو المسار` · `النتيجة المتوقعة` · `التراجع` · `المصدر`

يفرض `tools/builders/typed_cards.py` أسماء الحقول وترتيبها، ويحوّل Markdown مع تعطيل HTML الخام.

## حدود التحقق

اختبارات خط الإنتاج تتحقق من سلامة النقل والبنية وعدم اختراع نصوص غير مسجلة في سجل التعبئة. وتسمح بفئة `est` للتقديرات المستندة إلى معرفة عامة بنظام Windows بشرط أن تحمل القيمة المعروضة وسم «تقدير» صريحاً؛ أما المعلومات المنقولة من المصدر أو الوثائق الرسمية فتُراجع وفق فئاتها المنفصلة. لكنها لا تثبت أن كل أمر Windows آمن أو مناسب لكل جهاز؛ يجب تدقيق صحة الأوامر ومراجعها وتوافقها بشكل مستقل.

# معمارية التطبيق

## طبقات التطبيق

- `index.html`: نقطة الدخول، وهيكل الصفحة، وتحميل البيانات المولّدة ووحدة JavaScript الرئيسية.
- `data/generated/book.js`: كائن `window.BOOK` الذي يستهلكه القارئ؛ ملف ناتج عن البناء ولا يعدّل يدوياً.
- `src/app/`: تهيئة التطبيق، الحالة العامة، التوجيه وعرض الصفحات.
- `src/features/`: البحث، التنقل، الأقسام النوعية، المفضلة، تقدم القراءة والنسخ.
- `src/components/`: مكونات الواجهة المشتركة مثل نافذة البحث والتنبيهات.
- `src/services/`: الوصول إلى بيانات الكتاب والتخزين المحلي.
- `src/utils/`: أدوات DOM والنصوص ومعالجة اتجاه العربية والنصوص اللاتينية.
- `styles/`: طبقات CSS مقسمة حسب المسؤولية.
- `content/source/sections/`: ملفات المصدر النصي المقسّمة.
- `content/typed/`: بطاقات العرض التي تُحوّل إلى بيانات HTML/JSON عبر أداة البناء.

## تدفق البيانات

```text
content/source/sections/*.md ──┐
tools/typed/cards.json ────────┴─> تحقق المطابقة
content/typed/*.md + sections.json ─> typed_cards.py
tools/typed/chapter-map.json ───────> build_merged.py
                                      │
                                      v
                             data/generated/book.js
                                      │
                                      v
                         src/services/book-data.js
                                      │
                                      v
                               src/app/main.js
```

## التخزين

تُحفظ تفضيلات القارئ محلياً في `localStorage` باستخدام بادئة `wbb-`. لا تُرسل حالة القراءة أو المفضلة إلى خادم خارجي.

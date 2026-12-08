# خط إنتاج الأقسام النوعية (المرحلة 1)

المحتوى في `content/source/Windows_Black_Book.md` يبقى المصدر الوحيد. لا يُحرَّر أي ملف مولَّد يدوياً.

## السلسلة

```text
content/source/Windows_Black_Book.md      المصدر (42 فصلاً / 419 مدخلاً)
        │
        ├─ tools/typed/build_map.py       يسند كل مدخل إلى قسم من الأحد عشر
        │     ├─ tools/typed/assignment.json   قرار الإسناد لكل قسم/مدخل
        │     ├─ tools/typed/taxonomy.py       قواعد التصنيف الاحتياطية
        │     └─ tools/typed/map.json          الخريطة الناتجة (يقرأها المحوِّل)
        │
        ├─ tools/typed/make_docs.py       يكتب docs/type-map.md (الخريطة للقراءة)
        │
        ├─ tools/typed/convert_section.py <section> <file>
        │     └─ content/typed/03-commands.md  بطاقات القسم، نص المصدر حرفياً
        │
        ├─ tools/builders/typed_cards.py  يقرأ البطاقات ويتحقق من الحقول التسعة
        └─ tools/builders/build_merged.py يضيف book.typed إلى data/generated/book.js
```

## أوامر التشغيل

```bash
python3 tools/typed/build_map.py           # الخريطة
python3 tools/typed/make_docs.py           # docs/type-map.md
python3 tools/typed/convert_section.py commands 03-commands.md
python3 tools/typed/estimate.py            # تقدير التحويل الميكانيكي لكل قسم
python3 tools/build.py                     # data/generated/book.js
npm test && python3 -m unittest discover -s tests -p 'test_*.py'
```

## مخطط البطاقة (تسعة حقول، بهذا الترتيب، بلا حقل وقت)

`القسم` · `نسخة ويندوز` · `مستوى الخطر` · `المتطلبات` · `الخطوات` · `الأمر أو المسار` · `النتيجة المتوقعة` · `التراجع` · `المصدر`

`tools/builders/typed_cards.py` يرفض البناء إذا اختلف عدد الحقول أو ترتيبها أو ظهر حقل زائد.

## قواعد نقل النص

1. كل كتلة في المصدر (فقرة، بند، سطر اقتباس، كتلة كود، جدول) تنتقل كاملة إلى حقل واحد.
2. العنوان الغامق المعروف (`**النتيجة:**`، `**المتطلبات:**`، `**التوافق:**` …) يُعاد تسميته إلى اسم الحقل، وقيمته تنتقل حرفياً.
3. أي عنوان لا يقابل حقلاً من التسعة (مثل `**الفائدة:**` أو `**البيئة:**`) يبقى بنصه داخل «الخطوات» حتى لا يضيع شيء.
4. أي كتلة بلا عنوان تذهب إلى «الخطوات» بترتيب المصدر.
5. الحقل الذي لا يقابله نص يبقى فارغاً ويُحصى؛ لا تُخترع قيم.

## الإثبات

- `tools/typed/convert-audit.json`: لكل بطاقة عدد رموز المصدر، ورموز البطاقة، ورموز العناوين المعاد تسميتها، والحقول الفارغة.
- `tests/build/test_typed.py`: يتحقق من الحقول التسعة وترتيبها، ومن أن البطاقة لا تحتوي كلمة غير موجودة في المصدر، ومن أن كل كلمة في المصدر إما انتقلت إلى حقل أو كانت عنواناً معاد تسميته.

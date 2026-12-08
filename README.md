# Windows Black Book

الموقع قارئ كتاب تقني رقمي تفاعلي باللغة العربية، متوافق مع Windows 10/11، مبني بـ **Vanilla JavaScript ES Modules** وCSS مقسّم حسب المسؤولية، من دون إطار واجهات أو خادم API. تتضمن تجربة القراءة صفحة مركزية محدودة العرض، وفهرساً قابلاً للطي، وحفظ موضع القراءة ومفضلة للفصول والأقسام.

## تشغيل الموقع

```bash
python3 -m http.server 8000 --bind 0.0.0.0
```

ثم افتح `http://localhost:8000` محلياً، أو استخدم معاينة Arena عند تشغيل خادم المعاينة. يجب تشغيل الموقع عبر خادم HTTP لأن التطبيق يستخدم ES Modules؛ فتح `index.html` مباشرة غير مدعوم.

## تعديل المحتوى وبناء بيانات الموقع

1. حرّر المصدر `content/source/Windows_Black_Book.md`.
2. أعد بناء البيانات عبر:

   ```bash
   python3 tools/build.py
   ```

3. سيتحدّث الملف المولّد `data/generated/book.js`؛ لا تعدّله يدوياً.

تحتاج أدوات البناء إلى Python 3 والحزم `markdown-it-py` و`Pygments`؛ ثبّتها عبر `python3 -m pip install -r requirements.txt`.

## الاختبارات

```bash
npm test
python3 -m unittest discover -s tests -p 'test_*.py'
```

## بنية المشروع

```text
.
├── index.html
├── README.md
├── .gitignore
├── package.json
├── requirements.txt
├── src/
│   ├── app/                    # نقطة التشغيل والحالة العامة
│   ├── features/               # البحث والتنقل والمفضلة والتقدم والنسخ
│   ├── components/             # مكونات الواجهة المشتركة
│   ├── services/               # بيانات الكتاب والتخزين المحلي
│   ├── utils/                  # DOM والنصوص
│   └── types/                  # مخطط بيانات الكتاب
├── styles/                     # التصميم والهوية البصرية مقسّمة
├── assets/fonts/               # Kufam وJetBrains Mono وScheherazade New
├── data/generated/book.js      # بيانات الموقع المولّدة
├── content/
│   ├── source/                 # المصدر الحالي للكتاب
│   ├── archive/                # نسخ سابقة ومخرجات تاريخية
│   └── originals/              # الملفات المرفقة الأصلية
├── tools/
│   ├── build.py                # أمر البناء الافتراضي
│   └── builders/               # البناة الحالي والقديم
├── tests/                      # اختبارات وحدة وتكامل وبناء
└── docs/                       # توثيق المعمارية والمحتوى والبناء
```

## الهوية البصرية

تتوزع الهوية بين `styles/variables.css` وطبقة التصميم `styles/polish.css`: ورق دافئ `#F3F0E9`، أحمر إشارة `#C92D31`، حبر `#211D1B`، وKufam للنصوص مع JetBrains Mono للأوامر. تتوفر طبقة داكنة، وتراعي الحركات `prefers-reduced-motion` مع حالات تركيز لوحة مفاتيح واضحة.

## ملاحظات المحتوى

المصدر الحالي هو إصدار 5.1 مع 109 بطاقات أوامر CLI مدمجة في مواضعها. معلومات التوافق والخطورة والتراجع مأخوذة من مواد الكتاب والموسوعة؛ الأوامر ليست توصية بتنفيذها دون قراءة التحذيرات.
